"""Refresh only the public, compiled website shell; never copy site content or provider code."""
import re, sys, shutil, html
from pathlib import Path
dist = Path(sys.argv[1]).resolve()
site = Path(__file__).resolve().parent.parent / 'site'
source = (dist / 'get-involved/training/index.html').read_text()
origin = 'https://frontiernations.org'
def one(pattern, text):
    matches = re.findall(pattern, text, re.S)
    assert len(matches) == 1, (pattern, len(matches))
    return matches[0]
def absolute_links(text):
    return re.sub(r'href="(/[^"]*)"', lambda m: 'href="'+origin+m[1]+'"', text)
header = absolute_links(one(r'<header\b[^>]*>.*?</header>', source))
footer = absolute_links(one(r'<footer\b[^>]*>.*?</footer>', source))
nav_js = one(r'<script type="module">(var e=document\.querySelector\(.*?\})</script>', source)
assert 'data-site-navigation' in nav_js and 'fetch(' not in nav_js
def scope(tag, cls, text):
    return one(fr'<{tag}[^>]*class="[^"]*{cls}[^"]*"[^>]*(data-astro-cid-[a-z0-9]+)[^>]*>',text)
hero_scope = scope('section','page-hero',source)
form_scope = scope('section','article-subscribe--footer',footer)
# Retain the compiled footer layout and typography, but never copy the signup form,
# challenge, provider endpoint, fake key, modal or subscription client script.
signup = one(r'<form\b[^>]*data-article-subscribe.*?</form>', footer)
label = one(r'<span[^>]*data-prop="newsletter.emailLabel"[^>]*>(.*?)</span>',signup)
button = one(r'<span[^>]*data-submit-label="ready"[^>]*>(.*?)</span>',signup)
help_text = one(r'<p[^>]*id="article-subscribe-help-footer"[^>]*>(.*?)</p>',signup)
target = origin + '/blog/#footer-article-signup'
safe = f'<div class="footer-signup-redirect" {form_scope}><div class="signup-field" {form_scope}><span id="signup-email-label" {form_scope}>{label}</span><a class="signup-email" {form_scope} href="{target}" aria-labelledby="signup-email-label" aria-describedby="article-subscribe-help-footer">name@example.com</a></div><a class="btn" {form_scope} href="{target}" aria-describedby="article-subscribe-help-footer">{button}</a><p class="subscribe-help" id="article-subscribe-help-footer" {form_scope}>Enter your email on the Frontier Nations website. {help_text}</p></div>'
footer = footer.replace(signup,safe)
footer = re.sub(r'<dialog\b.*?</dialog>|<script\b.*?</script>','',footer,flags=re.S)
assert not re.search(r'<(?:form|input|script)\b|data-site-key|data-endpoint',footer)
# Assets are restricted to public shell styles and known public brand images.
css = re.findall(r'<link rel="stylesheet" href="(/_astro/[^"]+\.css)">',source)
assert css and all(re.fullmatch(r'/_astro/(?:BaseLayout|register-components)\.[\w-]+\.css',p) for p in css)
(site/'assets'/'compiled').mkdir(parents=True, exist_ok=True)
for old in (site/'assets'/'compiled').glob('*.css'): old.unlink()
for a in css: shutil.copyfile(dist/a.lstrip('/'),site/'assets'/'compiled'/Path(a).name)
styles = ''.join(re.findall(r'<style>.*?</style>',one(r'<head>.*?</head>',source),re.S))
# Use source scoped hero and footer CSS; all other library body CSS stays separate.
icons = re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>',source)
assets = ['brand/frontier-nations-menu-emblem.png','brand/frontier-nations-footer-logo-transparent.svg','favicon.ico','favicon-32x32.png','favicon-16x16.png','apple-touch-icon.png']
for a in assets:
    dest=site/a; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(dist/a,dest)
for p in site.rglob('*.html'):
    old=p.read_text()
    main=one(r'<main\b.*?</main>',old)
    hero=one(r'<section\b[^>]*class="[^"]*page-hero[^"]*"[^>]*>.*?</section>',main)
    hero=re.sub(r' data-astro-cid-[a-z0-9]+','',hero)
    hero=re.sub(r'<(section|div|nav|a|span|h1|p)(?=[\s>])',lambda m:m[0]+' '+hero_scope,hero)
    main=re.sub(r'<section\b[^>]*class="[^"]*page-hero[^"]*"[^>]*>.*?</section>',lambda _:hero,main,count=1,flags=re.S)
    title=one(r'<title>.*?</title>',old)
    desc=one(r'<meta name="description"[^>]*>',old)
    links=''.join(f'<link rel="stylesheet" href="/assets/compiled/{Path(a).name}">' for a in css)
    # Local preview pages keep their own title, description and noindex; no misleading canonical.
    doc='<!doctype html><html lang="en-NZ"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#571b35"><meta name="robots" content="noindex, nofollow">'+desc+title+''.join(icons)+links+styles+'<link rel="stylesheet" href="/assets/site.css"></head><body><a class="skip-link" href="#main">Skip to content</a>'+header+'<script type="module">'+nav_js+'</script>'+main+footer+'</body></html>\n'
    p.write_text(doc)
(site/'assets'/'navigation.js').unlink(missing_ok=True)
