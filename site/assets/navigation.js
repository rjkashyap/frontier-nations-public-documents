'use strict';
const header=document.querySelector('[data-site-navigation]');
const toggle=header.querySelector('.menu-toggle');
const links=header.querySelector('#primary-links');
const groups=[...header.querySelectorAll('.navigation-group')].map(element=>({element,button:element.querySelector('.submenu-toggle'),panel:element.querySelector('.navigation-submenu'),openedByHover:false}));
function setSubmenu(group,open){group.panel.hidden=!open;if(!open)group.openedByHover=false;group.button.setAttribute('aria-expanded',String(open));group.button.setAttribute('aria-label',(open?'Hide':'Show')+' '+group.button.dataset.submenuLabel+' submenu');}
function closeSubmenus(){groups.forEach(group=>setSubmenu(group,false))}
function openSubmenu(group){closeSubmenus();setSubmenu(group,true)}
function closeMenu(restoreFocus=false){links.classList.remove('is-open');toggle.setAttribute('aria-expanded','false');toggle.setAttribute('aria-label','Open navigation menu');closeSubmenus();if(restoreFocus)toggle.focus()}
toggle.addEventListener('click',()=>{if(links.classList.contains('is-open'))closeMenu();else{links.classList.add('is-open');toggle.setAttribute('aria-expanded','true');toggle.setAttribute('aria-label','Close navigation menu')}});
links.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>closeMenu()));
const desktopHover=matchMedia('(min-width: 851px) and (hover: hover)');
groups.forEach(group=>{group.button.addEventListener('click',event=>{if(event.detail>0&&group.openedByHover&&!group.panel.hidden){group.openedByHover=false;return}if(group.panel.hidden)openSubmenu(group);else setSubmenu(group,false)});group.element.addEventListener('pointerenter',()=>{if(desktopHover.matches){openSubmenu(group);group.openedByHover=true}});group.element.addEventListener('pointerleave',()=>{if(desktopHover.matches&&!group.element.contains(document.activeElement))setSubmenu(group,false)});group.element.addEventListener('focusout',()=>setTimeout(()=>{if(!group.element.contains(document.activeElement))setSubmenu(group,false)},0))});
document.addEventListener('click',event=>{if(event.target instanceof Node&&!header.contains(event.target))closeMenu()});
document.addEventListener('keydown',event=>{if(event.key!=='Escape')return;const group=groups.find(x=>!x.panel.hidden);if(group){setSubmenu(group,false);group.button.focus();event.preventDefault()}else if(links.classList.contains('is-open')){closeMenu(true);event.preventDefault()}});
matchMedia('(max-width: 850px)').addEventListener('change',()=>closeMenu());
