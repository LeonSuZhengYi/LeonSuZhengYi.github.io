"""Rebuild the Stein article from Markdown (requires: pip install mistune)."""
from datetime import date
from html import escape
from pathlib import Path
import re

import mistune

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'blog/singular-integrals-elliptic-estimates.md'
raw = SOURCE.read_text(encoding='utf-8')
front = re.match(r'\A---\n(.*?)\n---\n\n', raw, re.S)
assert front, 'Missing front matter'
meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', front[1], re.M))
title, description = meta['title'], meta['description']
published = date.fromisoformat(meta['date'])
body = raw[front.end():]
assert body.startswith('# ' + title + '\n')
body = body.split('\n', 1)[1].lstrip('\n')

# Preserve TeX before Markdown interprets backslashes, underscores, or stars.
math = []
def protect(match, display=False):
    tex = escape(match[1], quote=False)
    token = f'ZMATHTOKEN{len(math)}Z'
    math.append(('<div class="math-display">\\[' + tex + '\\]</div>')
                if display else ('<span class="math-inline">\\(' + tex + '\\)</span>'))
    return '\n\n' + token + '\n\n' if display else token

body = re.sub(r'\\\[(.*?)\\\]', lambda m: protect(m, True), body, flags=re.S)
body = re.sub(r'(?<!\$)\$(?!\$)([^\n$]+?)(?<!\$)\$(?!\$)', protect, body)
rendered = mistune.create_markdown(escape=True, plugins=['table'])(body)
for i, value in enumerate(math):
    token = f'ZMATHTOKEN{i}Z'
    rendered = rendered.replace('<p>' + token + '</p>', value).replace(token, value)
assert not re.search(r'ZMATHTOKEN\d+Z', rendered)
rendered = rendered.replace('<table>', '<div class="table-scroll" role="region" aria-label="Scrollable mathematical table" tabindex="0"><table>')
rendered = rendered.replace('</table>', '</table></div>')

page = r'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>__TITLE__ | Zhengyi Su</title>
  <meta name="description" content="__DESCRIPTION__">
  <script src="../theme.js"></script>
  <link rel="stylesheet" href="../styles.css?v=20261219-11">
  <script>window.MathJax={tex:{inlineMath:[["\\(","\\)"]],displayMath:[["\\[","\\]"]]},options:{skipHtmlTags:["script","noscript","style","textarea","pre","code"]}};</script>
  <script defer src="../article-toc.js?v=20261219"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="topbar" id="top">
    <div class="topbar-inner">
      <a class="brand" href="../" aria-label="Zhengyi Su home">Zhengyi Su</a>
      <nav aria-label="Main navigation">
        <a href="../">Home</a>
        <a href="../papers.html">Papers</a>
        <a href="../blog.html" aria-current="page">Blog</a>
      </nav>
      <button type="button" class="theme-switch" aria-label="Dark mode" hidden>
        <svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 14.1A9 9 0 0 1 9.9 3.2 9 9 0 1 0 20.8 14.1Z"/></svg>
        <svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5"/></svg>
      </button>
    </div>
  </header>
  <main class="article-layout" id="main">
    <article>
      <header class="post-header">
        <a class="back-link" href="../blog.html">← Blog</a>
        <h1>__HEADING__</h1>
        <p class="post-subtitle">Three PDE estimates through singular integrals, spherical harmonics, and Littlewood–Paley theory.</p>
        <time datetime="__DATE__">__PRETTY_DATE__</time>
      </header>
      <aside class="article-toc" aria-label="Table of contents">
        <p class="toc-title">On this page</p>
        <nav data-article-toc="nested"></nav>
      </aside>
      <div class="post-body">
__BODY__
      </div>
    </article>
  </main>
  <footer class="site-footer">
    <span>© Zhengyi Su</span>
    <nav class="profile-links" aria-label="Profile links">
      <a href="https://github.com/LeonSuZhengYi">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .7a11.5 11.5 0 0 0-3.64 22.4c.58.1.79-.25.79-.56v-2.13c-3.21.7-3.88-1.36-3.88-1.36-.53-1.33-1.28-1.68-1.28-1.68-1.04-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.56-.3-5.25-1.28-5.25-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.16 1.18a11 11 0 0 1 5.76 0c2.19-1.49 3.15-1.18 3.15-1.18.64 1.59.24 2.76.12 3.05.74.81 1.19 1.84 1.19 3.1 0 4.43-2.7 5.4-5.27 5.68.42.36.78 1.06.78 2.14v3.15c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .7Z"/></svg>
        GitHub
      </a>
      <a href="https://openreview.net/profile?id=~Zhengyi_Su1">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M12 6C9 4 5 4 2 4.5v14C5 18 9 18 12 20c3-2 7-2 10-1.5v-14C19 4 15 4 12 6Zm0 0v14"/></svg>
        OpenReview
      </a>
    </nav>
    <a href="#top">Back to top <span aria-hidden="true">↑</span></a>
  </footer>
</body>
</html>
'''
for key, value in {'TITLE': escape(title),
                   'HEADING': escape(title).replace('Chapters 1–4', '<span style="white-space:nowrap">Chapters 1–4</span>'),
                   'DESCRIPTION': escape(description),
                   'DATE': published.isoformat(),
                   'PRETTY_DATE': f'{published:%B} {published.day}, {published.year}',
                   'BODY': rendered}.items():
    page = page.replace('__' + key + '__', value)
assert len(re.findall(r'(?<!\\)\\\[', rendered)) == len(re.findall(r'(?<!\\)\\\]', rendered))
assert len(re.findall(r'(?<!\\)\\\(', rendered)) == len(re.findall(r'(?<!\\)\\\)', rendered))
output = SOURCE.with_suffix('.html')
output.write_text(page, encoding='utf-8')
print(f'Built {output.relative_to(ROOT)} ({len(math)} TeX expressions)')
