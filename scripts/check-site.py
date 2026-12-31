#!/usr/bin/env python3
"""Check wording, links, page metadata and the sitemap. Standard library only."""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://pgvozdev1973.github.io/'
errors = []


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids, self.meta, self.canonical = [], set(), {}, None
        self.title, self.ld, self.article, self.levels = '', [], '', []
        self.stack = None
        self.in_article = False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.add(a['id'])
        if tag in ('a', 'link') and a.get('href') or tag in ('img', 'script') and a.get('src'):
            self.links.append(a.get('href') or a.get('src'))
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a['href']
        if tag == 'meta' and a.get('name'):
            self.meta[a['name']] = a.get('content', '')
        if tag == 'title' or tag == 'script' and a.get('type') == 'application/ld+json':
            self.stack = tag
            if tag == 'script':
                self.ld.append('')
        if re.fullmatch('h[1-6]', tag):
            self.levels.append(int(tag[1]))
        if a.get('id') == 'canonical-text':
            self.in_article = True
        elif self.in_article and tag in ('p', 'li', 'br', 'td', 'th', 'tr') or re.fullmatch('h[1-6]', tag):
            self.article += ' '
            if tag == 'li' and a.get('value'):
                self.article += a['value'] + '. '

    def handle_endtag(self, tag):
        if tag == self.stack:
            self.stack = None
        if tag == 'article':
            self.in_article = False

    def handle_data(self, data):
        if self.stack == 'title':
            self.title += data
        elif self.stack == 'script':
            self.ld[-1] += data
        elif self.in_article:
            self.article += data


def plain(source):
    """The words of a Markdown source with only its markup removed."""
    source = re.sub(r'^\|[-:| ]+\|$', '', source, flags=re.M)
    source = re.sub(r'^(#{1,5}|>|[-*]) ', '', source, flags=re.M)
    source = re.sub(r'^\|.*\|$', lambda m: m[0].replace('|', ' '), source, flags=re.M)
    source = re.sub(r'\[([^\]]+)\]\([^)\s]+\)', r'\1', source)
    return re.sub(r'[*`]', '', source).split()


pages = {p.relative_to(ROOT).as_posix(): Page(p.read_text(encoding='utf-8')) for p in sorted(ROOT.rglob('*.html'))}


def local(url):
    path = unquote(urlparse(url).path).lstrip('/')
    return path + 'index.html' if not path or path.endswith('/') else path


titles, descriptions = defaultdict(list), defaultdict(list)
for name, page in pages.items():
    url = BASE + name.removesuffix('index.html')
    if page.canonical != url:
        errors.append(f'{name}: canonical is {page.canonical}, expected {url}')
    if page.levels.count(1) != 1:
        errors.append(f'{name}: {page.levels.count(1)} h1 headings')
    titles[page.title].append(name)
    descriptions[page.meta.get('description', '')].append(name)
    if 'noindex' in page.meta.get('robots', ''):
        errors.append(f'{name}: noindex')
    if not page.ld:
        errors.append(f'{name}: no structured data')
    for block in page.ld:
        try:
            json.loads(block)
        except ValueError as error:
            errors.append(f'{name}: structured data: {error}')
    for link in page.links:
        target = urljoin(url, link)
        if not target.startswith(BASE):
            continue
        path, fragment = local(target), unquote(urlparse(target).fragment)
        if not (ROOT / path).is_file():
            errors.append(f'{name}: broken link {link}')
        elif fragment and path in pages and fragment not in pages[path].ids:
            errors.append(f'{name}: missing anchor {link}')
for kind, seen in (('title', titles), ('description', descriptions)):
    for value, names in seen.items():
        if not value.strip() or len(names) > 1:
            errors.append(f'missing or duplicate {kind} {value!r}: {", ".join(names)}')

ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
listed = [node.text for node in ET.parse(ROOT / 'sitemap.xml').iter(ns + 'loc')]
if len(listed) != len(set(listed)):
    errors.append('sitemap: duplicate entries')
for url in listed:
    if not (ROOT / local(url)).is_file():
        errors.append(f'sitemap: missing file {url}')
for name in pages:
    if BASE + name.removesuffix('index.html') not in listed:
        errors.append(f'sitemap: {name} is not listed')

# Wording: each generated page must contain exactly the words of its source.
compared = 0
for name, page in pages.items():
    source = ROOT / (name.removesuffix('.html') + '.md')
    if 'canonical-text' in page.ids and source.is_file():
        compared += 1
        if page.article.split() != plain(source.read_text(encoding='utf-8')):
            errors.append(f'{name}: wording differs from {source.name}')
sections = sorted(n for n in pages if n.startswith('read/section-'))
words = [w for n in sections for w in pages[n].article.split()]
if words != plain((ROOT / 'mst-v5.15-en.md').read_text(encoding='utf-8')):
    errors.append('read/section-*.html: wording differs from mst-v5.15-en.md')

print(f'{len(pages)} pages, {len(listed)} sitemap entries; {compared} full pages and {len(sections)} sections compared with their sources.')
for error in errors:
    print('ERROR', error)
sys.exit(bool(errors))
