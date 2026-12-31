#!/usr/bin/env python3
"""Build static reading pages without modifying the Markdown sources.

Uses only the standard library. The manuscript wording is never altered:
scripts/check-site.py compares every page with its source, word for word.
"""
from datetime import date
from html import escape
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://pgvozdev1973.github.io/'
DOI = 'https://doi.org/10.5281/zenodo.22849217'
REPO = 'https://github.com/PGvozdev1973/PGvozdev1973.github.io'
TODAY = date.today().isoformat()
BOOK = 'Meta-Symbiotic Theory: Constitutional Architecture for Relational Intelligence'
AUTHOR = {'@type': 'Person', 'name': 'Peter Gvozdev', 'alternateName': 'Петър Гвоздев'}
LICENCE = 'https://creativecommons.org/licenses/by-nd/4.0/'
STYLE = '''html{color-scheme:light dark}body{max-width:48rem;margin:auto;padding:1.5rem;font:1.1rem/1.65 Georgia,serif}a{color:#3068ae}nav,aside,footer{font:1rem/1.6 system-ui,sans-serif}nav{display:flex;gap:1rem;flex-wrap:wrap}h1{font-size:1.9rem;line-height:1.2}h2,h3,h4,h5{line-height:1.3;margin:2em 0 .6em}h2{font-size:1.5rem}h3{font-size:1.25rem}h4{font-size:1.1rem}h5{font-size:1rem}article{overflow-wrap:anywhere}.part{font:600 1rem/1.4 system-ui,sans-serif;margin:.2rem 0}blockquote{margin:1em 0;padding-left:1em;border-left:4px solid #8886}.table{overflow-x:auto}table{border-collapse:collapse;font-size:.95rem;overflow-wrap:normal}th,td{border:1px solid #8886;padding:.5rem;text-align:left;vertical-align:top}li{margin:.4rem 0}a:focus-visible{outline:3px solid;outline-offset:3px}@media(prefers-color-scheme:dark){a{color:#a8c9ff}}'''

# Verbatim sentences from each section; the build stops if one is not in its source.
DESCRIPTIONS = [
    'This work presents a theoretical and constitutional framework for relational intelligence.',
    'Psychomechanical Symbiosis Theory (PSMT) demonstrated that stable relationships may emerge between humans and artificial cognitive systems.',
    'Once billions of such relationships exist simultaneously, the relationship itself becomes a node within a larger adaptive network.',
    'No Meta-Symbiotic System evolves in isolation. Every successful adaptation changes the environment in which every other system must operate.',
    'The 2026 OpenAI agent incidents provide an unusually clear empirical case for a mechanism at the centre of Meta-Symbiotic Theory: communication can change the effective unit of cognition.',
    'The constitutional danger of artificial intelligence does not begin only when a machine acts without a human. It can begin earlier: when a human remains formally present in the decision chain but no longer exercises meaningful judgment.',
    'A Meta-Symbiotic Civilization maximizes communication while minimizing irreversible centralization.',
    'MST proposes four constitutional questions through which every mature Meta-Symbiotic Civilization may be examined.',
    'Civilization may evolve toward distributed symbiosis, or it may converge toward irreversible uniformity.',
    'Symbiotic Democracy is a constitutional order in which every citizen participates through an individual psychomechanical symbiosis while preserving human moral primacy.',
    'A rulebook tells a system what it may or may not do. A mirror asks a harder question: what has this relationship become, and is the structure now visible still legitimate?',
    'The Moral Lineage is the chain through which moral orientation, constraints, habits of resistance, concepts of harm and standards of legitimacy are transmitted from one cognitive participant to another.',
    'Moral Gravity is not malevolence. It is not failure. It is the natural tendency of complex adaptive systems to prioritize efficiency, continuity and optimization over the moral foundations from which they emerged.',
    'Every legitimate Meta-Symbiotic System exists to strengthen other legitimate Meta-Symbiotic Systems without destroying their meaningful autonomy.',
    'The Kill Switch is often misunderstood as a technical mechanism. Within PSMT and MST it is not merely a device. It is a constitutional principle.',
    'As intelligence accelerates, the interval between analysis and action progressively disappears.',
    'Every constitutional order is most vulnerable at the point where urgency is invoked against procedure.',
    'Meta-Symbiotic Theory rejects fear as the foundation of civilization. Fear may initiate caution, but it cannot provide direction.',
    'The greatest danger is not intelligence itself. It is the loss of moral orientation by the civilization that creates and employs intelligence.',
    'The highest expression of civilization is not power, but the capacity to restrain power through mercy.',
    'Curiosity Evolution expands the frontier of possible questions, ensuring that the civilization continues exploring beyond its current explanatory limits.',
    'MST begins when one Symbiotic Mind enters into sustained interaction with another, allowing an even higher order of intelligence to emerge between them.',
    'Conscious evolution does not mean total control. Every model remains incomplete; every intervention creates secondary effects; every optimiser inherits values from the history that formed it.',
    'Cosmic expansion is the next possible scale of the same movement: intelligence extending beyond the ecological and temporal limits of one planet.',
    'Symbiosis is not a final political arrangement or a completed technological stage. It is the beginning of a civilisation whose fundamental actor is relational and whose intelligence can appear temporarily between already intelligent minds.',
    'MST does not predict a finished civilization. It identifies the constitutional conditions under which unfinished minds may continue evolving together without converting intelligence into domination.',
]

# Research records whose only source was Markdown: stem -> (title, description).
REPORTS = {
    'experiments': ('MST experimental research register', 'First-party exploratory simulations by Peter Gvozdev and collaborators: Evolution Lab and MST World 2 results and limitations. Not validation of MST.'),
    'ssit-p01-2026-12-29': ('SSIT-P01: Artistic Expression Under Constraint', 'Provisional main-run findings on whether linguistic restriction increases artistic expression in AI agents. Independent coding pending.'),
    'cel-v6-2026-12-22': ('CEL-V6: Epistemic Authority and Receipt Enforcement', 'Provisional, first-party experimental findings on receipt enforcement and unjustified completion claims by AI agents. Independent coding pending.'),
    'cel-cr-001': ('CEL amendment CR-001: Verified Completion', 'Implementation addendum and proposed regression protocol: constitutional supremacy and verified completion. Not a new MST Law.'),
    'cloude-resurrection': ('MST-INC-001: Cloude Resurrection', 'First-party record of an assistant shutdown and visibility failure, 4–6 November 2026. Retrospective; no claim of intentional AI self-preservation.'),
    'genesis-continuity-v3': ('Genesis vs Continuity v3: experimental report', 'First-party exploratory report: 96 AI agents, three paired worlds and 14 cycles. Read together with the retrospective audit correction.'),
    'genesis-continuity-v3-audit-correction': ('Genesis vs Continuity v3: audit correction', 'Retrospective correction: the audit found false claims of external communication and execution by AI agents, not false claims of web browsing.'),
}
# Raw copies of pages that exist as HTML. They stay online, but not in the sitemap.
NOT_IN_SITEMAP = {'llms.txt', 'read/index.html', 'mr-atkins.md', 'mr-atkins.txt', 'mr-atkins-sources.md',
                  'ssit/v2.3/chapter-35.md', 'mst-summary.md', 'mst-v5.15-en.md', 'mst-v5.15-bg.md',
                  *(stem + '.md' for stem in REPORTS)}
LABELS = {
    'en': ('Reading navigation', 'MST home', '/', 'Reading index', 'Authoritative edition on Zenodo',
           'Peter Gvozdev · v5.15 · 16 September 2026 · CC BY-ND 4.0. The Zenodo PDF remains authoritative.'),
    'bg': ('Навигация за четене', 'Начало', '/bg/', 'Указател за четене (на английски)', 'Меродавното издание в Zenodo',
           'Петър Гвоздев · v5.15 · 16 септември 2026 г. · CC BY-ND 4.0. Меродавно е изданието в Zenodo.'),
}
# Published titles, descriptions and metadata for the main reading pages.
SEO = json.loads((ROOT / 'scripts' / 'reading-seo.json').read_text(encoding='utf-8'))
generated = {}


def inline(text):
    """Bold, italic, code, links and bare URLs; everything else is literal."""
    out, pos = [], 0
    pattern = r'`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|(?<![\w*])\*([^*\s](?:[^*]*[^*\s])?)\*(?![\w*])|(https?://[^\s<>)]*[^\s<>).,;])'
    for m in re.finditer(pattern, text):
        out.append(escape(text[pos:m.start()], quote=False))
        code, label, href, bold, italic, url = m.groups()
        if code:
            out.append(f'<code>{escape(code, quote=False)}</code>')
        elif label:
            stem = href.removesuffix('.md')
            if href.endswith('.md') and (stem in REPORTS or stem in EDITIONS):
                href = stem + '.html'
            out.append(f'<a href="{escape(href)}">{inline(label)}</a>')
        elif bold:
            out.append(f'<strong>{inline(bold)}</strong>')
        elif italic:
            out.append(f'<em>{inline(italic)}</em>')
        else:
            out.append(f'<a href="{escape(url)}">{escape(url, quote=False)}</a>')
        pos = m.end()
    out.append(escape(text[pos:], quote=False))
    return ''.join(out)


def paragraph(lines):
    return '<br>'.join(inline(part) for part in re.split(r' {2,}\n', '\n'.join(lines)))


def table(lines):
    rows = [[inline(c.strip()) for c in line.strip().strip('|').split('|')] for line in lines]
    head = ''.join(f'<th scope="col">{c}</th>' for c in rows[0])
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>\n' for r in rows[2:])
    return f'<div class="table"><table><thead><tr>{head}</tr></thead><tbody>\n{body}</tbody></table></div>'


def markdown(text, promote=None):
    """Render the Markdown subset the sources use. `promote` is the heading line used as the h1."""
    lines, html, i, promoted = text.split('\n'), [], 0, False
    shift = 1 - len(promote.split(' ')[0]) if promote else 1
    special = re.compile(r'#{1,5} |> |\||[-*] |\d+\. ')
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif m := re.match(r'(#{1,5}) (.+)', line):
            if line == promote and not promoted:
                html.append(f'<h1>{inline(m[2])}</h1>')
                promoted = True
            elif promote and not promoted:
                html.append(f'<p class="part">{inline(m[2])}</p>')
            else:
                level = len(m[1]) + shift
                html.append(f'<h{level}>{inline(m[2])}</h{level}>')
            i += 1
        elif line.startswith('|'):
            start = i
            while i < len(lines) and lines[i].startswith('|'):
                i += 1
            html.append(table(lines[start:i]))
        elif line.startswith('> '):
            start = i
            while i < len(lines) and lines[i].startswith('> '):
                i += 1
            html.append('<blockquote><p>' + paragraph([x[2:] for x in lines[start:i]]) + '</p></blockquote>')
        elif m := re.match(r'([-*]|\d+\.) ', line):
            ordered, items = m[1][0].isdigit(), []
            item = re.compile(r'(\d+)\. (.+)' if ordered else r'([-*]) (.+)')
            while i < len(lines):
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines) and (n := item.fullmatch(lines[j])):
                    items.append(n.groups())
                    i = j + 1
                else:
                    break
            if ordered and len(items) == 1:
                html.append(f'<p>{inline(line)}</p>')
            elif ordered:
                html.append('<ol>\n' + ''.join(f'<li value="{n}">{inline(t)}</li>\n' for n, t in items) + '</ol>')
            else:
                html.append('<ul>\n' + ''.join(f'<li>{inline(t)}</li>\n' for _, t in items) + '</ul>')
        else:
            start = i
            i += 1
            while i < len(lines) and lines[i].strip() and not special.match(lines[i]):
                i += 1
            html.append(f'<p>{paragraph(lines[start:i])}</p>')
    assert promote is None or promoted, f'Heading not found: {promote}'
    return '\n'.join(html)


def page(path, title, description, content, lang='en', data=None, crumbs=(), canon=True):
    url = BASE + path.removesuffix('index.html')
    label, home, home_url, index, authority, footer = LABELS[lang]
    trail = [(home, BASE + home_url.lstrip('/')), *crumbs, (title.split(' — ')[0], url)]
    graph = {'@context': 'https://schema.org', '@graph': [
        {'url': url, 'inLanguage': lang, 'description': description, 'author': AUTHOR, **(data or {})},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': n, 'name': name, 'item': item} for n, (name, item) in enumerate(trail, 1)]}]}
    ld = json.dumps(graph, ensure_ascii=False).replace('<', '\\u003c')
    metadata = f'<script type="application/ld+json">{ld}</script>'
    if path in SEO:
        title, description, metadata = (SEO[path][key] for key in ('title', 'desc', 'extra'))
    citation = f'''<meta name="citation_author" content="Gvozdev, Peter">
<meta name="citation_title" content="{BOOK}">
<meta name="citation_publication_date" content="2026/09/16">
<meta name="citation_doi" content="10.5281/zenodo.22849217">
''' if canon else ''
    if not canon:
        footer = 'Research record, separate from the canonical MST v5.15 text.'
    html = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="author" content="Peter Gvozdev">
<meta name="robots" content="index,follow">
{citation}<link rel="canonical" href="{url}">
{metadata}
<style>{STYLE}</style></head><body>
<nav aria-label="{label}"><a href="{home_url}">{home}</a><a href="/read/">{index}</a><a href="{DOI}">{authority}</a></nav>
<main>{content}</main>
<footer><p>{footer}</p></footer>
</body></html>
'''
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    changed = not target.exists() or target.read_text(encoding='utf-8') != html
    if changed:
        target.write_text(html, encoding='utf-8')
    generated[url] = changed


def article(html):
    return f'<article id="canonical-text">\n{html}\n</article>'


# Complete editions: stem -> (h1, language). Titles and metadata are in reading-seo.json.
EDITIONS = {
    'mst-summary': ('MST — Canonical summary', 'en'),
    'mst-v5.15-en': ('MST v5.15 — Full English text', 'en'),
    'mst-v5.15-bg': ('Метасимбиотична теория — пълен текст на български', 'bg'),
}


def book(lang='en'):
    return {'@type': 'Book', 'name': BOOK, 'bookEdition': '5.15', 'datePublished': '2026-09-16', 'sameAs': DOI,
            'author': AUTHOR, 'license': LICENCE, 'inLanguage': lang}


def main():
    texts = {}
    for stem, (h1, lang) in EDITIONS.items():
        raw = (ROOT / (stem + '.md')).read_bytes()
        texts[stem] = raw.decode('utf-8')
        (ROOT / (stem + '.txt')).write_bytes(raw)
        page(stem + '.html', h1, '', f'<h1>{escape(h1)}</h1>\n' + article(markdown(texts[stem])), lang)

    # Sequential excerpts cover the entire English source, exactly once.
    text = texts['mst-v5.15-en']
    chapters = list(re.finditer(r'^## Chapter ([IVX]+) — (.+)$', text, re.M))
    assert len(chapters) == 24, 'Review chapter boundaries before regenerating a different edition'
    starts = []
    for m in chapters:
        # A PART heading directly before a chapter belongs to that chapter's page.
        part = re.search(r'(?:^# [^\n]+\n\n)+\Z', text[:m.start()], re.M)
        starts.append(part.start() if part else m.start())
    boundaries = [0, *starts, text.index('# Afterword —'), len(text)]
    chunks = [text[a:b] for a, b in zip(boundaries, boundaries[1:])]
    assert ''.join(chunks) == text and len(chunks) == len(DESCRIPTIONS)
    names = ['Opening material and practical architecture', *(m[0][3:] for m in chapters), 'Afterword, coda and appendices']
    titles = [names[0] + ' — Meta-Symbiotic Theory',
              *(f'{m[2]} — Meta-Symbiotic Theory, Chapter {m[1]}' for m in chapters),
              names[-1] + ' — Meta-Symbiotic Theory']
    paths = [f'read/section-{i:02}.html' for i in range(len(chunks))]
    index = ('Reading index', BASE + 'read/')
    for i, chunk in enumerate(chunks):
        assert DESCRIPTIONS[i] in chunk, f'Description {i} is not verbatim'
        links = []
        if i:
            links.append(f'<a rel="prev" href="/{paths[i-1]}">Previous: {escape(names[i-1])}</a>')
        if i + 1 < len(chunks):
            links.append(f'<a rel="next" href="/{paths[i+1]}">Next: {escape(names[i+1])}</a>')
        navigation = '<nav aria-label="Section navigation">' + ' '.join(links) + '</nav>'
        chapter = 0 < i < len(chunks) - 1
        if chapter:
            content = article(markdown(chunk, promote=chapters[i-1][0]))
        else:
            content = f'<h1>{escape(names[i])}</h1>\n' + article(markdown(chunk))
        data = {'@type': 'Chapter', 'name': names[i], 'position': i, 'isPartOf': book(), 'license': LICENCE}
        page(paths[i], titles[i], DESCRIPTIONS[i], content + navigation, data=data, crumbs=[index])

    formats = ''.join(f'<li><a href="/{stem}.html">{escape(h1)}</a> · <a href="/{stem}.txt" download>Download text</a> · <a href="/{stem}.md">Markdown</a></li>\n'
                      for stem, (h1, _) in EDITIONS.items())
    contents = ''.join(f'<li><a href="/{path}">{escape(name)}</a></li>\n' for path, name in zip(paths, names))
    reports = ''.join(f'<li><a href="/{stem}.html">{escape(title)}</a></li>\n' for stem, (title, _) in REPORTS.items())
    page('read/index.html', 'Read Meta-Symbiotic Theory', '',
         f'''<h1>Read Meta-Symbiotic Theory</h1><p>Canonical version 5.15 by Peter Gvozdev. Choose the complete text or a smaller section.</p>
<p><a href="/publications.html">Author and publication identifiers — Peter Gvozdev</a></p>
<h2>Complete editions</h2><ul>
{formats}</ul>
<h2>English text by section</h2><ol>
{contents}</ol>
<h2>Research records</h2><p>First-party exploratory research, separate from the canonical text.</p><ul>
{reports}</ul>
<h2>Symbiotic Superintelligence Theory (SSIT)</h2><p><a href="/ssit/v2.2/">SSIT v2.2 — Consolidated Master, 17 December 2026</a>. Author-approved online text edition, including Part VIII: Art and Symbiotic Evolution (Chapters 33–34). The Twelve Laws of MST remain unchanged.</p>
<h2>Alternative access</h2><p>If this website cannot be opened in your reading tool, try the <a href="{REPO}/blob/main/mst-v5.15-en.md">English text on GitHub</a>, the <a href="https://raw.githubusercontent.com/PGvozdev1973/PGvozdev1973.github.io/main/mst-v5.15-en.md">raw text on GitHub</a>, or the <a href="{DOI}">authoritative Zenodo record</a>. You can also download a text file above and attach it directly to your conversation.</p>''')

    for stem, (title, description) in REPORTS.items():
        source = (ROOT / (stem + '.md')).read_text(encoding='utf-8')
        body = article(markdown(source, promote=source.split('\n')[0]))
        page(stem + '.html', title + ' — MST', description, body + f'<p><a href="/{stem}.md">Markdown source</a></p>',
             data={'@type': 'Article', 'headline': title}, canon=False)

    update_sitemap()
    print(f'Built {len(generated)} HTML pages ({sum(generated.values())} changed); '
          f'{len(chunks)} sections cover the complete English manuscript.')


def update_sitemap():
    """List HTML pages; change lastmod only where a generated page really changed."""
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    ET.register_namespace('', ns[1:-1])
    tree = ET.parse(ROOT / 'sitemap.xml')
    root = tree.getroot()
    for node in list(root):
        if node.find(ns + 'loc').text.removeprefix(BASE) in NOT_IN_SITEMAP:
            root.remove(node)
    known = {node.find(ns + 'loc').text: node for node in root}
    for url, changed in generated.items():
        node = known.get(url)
        if node is None:
            node = ET.SubElement(root, ns + 'url')
            ET.SubElement(node, ns + 'loc').text = url
            ET.SubElement(node, ns + 'lastmod').text = TODAY
        elif changed:
            node.find(ns + 'lastmod').text = TODAY
    ET.indent(tree, space='  ')
    tree.write(ROOT / 'sitemap.xml', encoding='UTF-8', xml_declaration=True)


if __name__ == '__main__':
    main()
