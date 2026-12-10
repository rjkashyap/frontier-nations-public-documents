"""Copy public inbox documents into sections and render the static library."""
from hashlib import sha256
from html import escape
from pathlib import Path
import re
import shutil
import subprocess
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = {
    "disciple-making": ("Disciple making", ("disciple", "discipleship", "mentoring")),
    "church-and-mission": ("Church and mission", ("church", "mission", "outreach", "evangelism")),
    "leadership": ("Leadership", ("leadership", "leader", "coaching", "team")),
    "bible-and-prayer": ("Bible and prayer", ("bible", "scripture", "prayer", "devotional")),
    "general": ("General training", ()),
}
EXTENSIONS = {".md", ".txt", ".pdf", ".docx"}


def text_sample(path):
    """Read a bounded text sample; fall back to the filename when unavailable."""
    extension = path.suffix.lower()
    if extension in {".md", ".txt"}:
        with path.open("rb") as source:
            return source.read(64_000).decode("utf-8", errors="replace")
    if extension == ".docx":
        try:
            with ZipFile(path) as archive, archive.open("word/document.xml") as document:
                return re.sub(r"<[^>]*>", " ", document.read(64_000).decode("utf-8", errors="replace"))
        except (BadZipFile, KeyError, RuntimeError):
            return ""
    if shutil.which("pdftotext"):
        try:
            result = subprocess.run(
                ["pdftotext", "-f", "1", "-l", "3", str(path), "-"],
                capture_output=True, check=True, timeout=10,
            )
            return result.stdout[:64_000].decode("utf-8", errors="replace")
        except (subprocess.SubprocessError, OSError):
            return ""
    return ""


def section_for(title, content):
    scores = {}
    for slug, (_, keywords) in SECTIONS.items():
        scores[slug] = sum(
            3 * len(re.findall(rf"\b{word}\b", title.casefold()))
            + min(3, len(re.findall(rf"\b{word}\b", content.casefold())))
            for word in keywords
        )
    best = max(scores, key=scores.get)
    return best if scores[best] else "general"


def render(title, content, base):
    return f"""<!doctype html>
<html lang="en-NZ">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Frontier Nations</title>
<link rel="stylesheet" href="{base}assets/frontier-nations.css">
</head>
<body>
<header><div class="wrap"><a href="{base}index.html">Frontier Nations</a></div></header>
<main class="wrap" id="main"><h1>{escape(title)}</h1>{content}</main>
<footer><div class="wrap">Frontier Nations · Public training library</div></footer>
</body>
</html>
"""


def organise():
    training = ROOT / "training"
    for source in sorted((ROOT / "inbox").rglob("*")):
        if source.is_symlink() or not source.is_file():
            continue
        extension = source.suffix.lower()
        if extension not in EXTENSIONS or source.stat().st_size > 25_000_000:
            if source.name != ".gitkeep":
                print(f"Skipped unsupported or oversized inbox file: {source.name!r}")
            continue
        title = re.sub(r"[-_]+", " ", source.stem)
        section = section_for(title, text_sample(source))
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:72] or "document"
        digest = sha256(source.read_bytes()).hexdigest()[:16]
        target = training / section / f"{slug}--{digest}{extension}"
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)

    links = []
    for section, (title, _) in SECTIONS.items():
        directory = training / section
        directory.mkdir(parents=True, exist_ok=True)
        items = []
        for file in sorted(directory.iterdir()):
            if not file.is_file() or file.is_symlink() or file.suffix not in EXTENSIONS:
                continue
            label = file.stem.split("--")[0].replace("-", " ")
            items.append(f'<li><a href="{escape(file.name, quote=True)}" download>{escape(label)}</a> <small>{file.suffix[1:].upper()}</small></li>')
        body = "<ul>" + "".join(items) + "</ul>" if items else "<p>No documents published in this section yet.</p>"
        (directory / "index.html").write_text(render(title, body, "../../"), encoding="utf-8")
        links.append(f'<li><a href="training/{section}/">{escape(title)}</a> · {len(items)}</li>')

    body = "<p>Browse public training documents by topic.</p><ul>" + "".join(links) + "</ul>"
    (ROOT / "index.html").write_text(render("Training library", body, "./"), encoding="utf-8")


if __name__ == "__main__":
    organise()
