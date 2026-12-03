"""Clean URLs: turn internal links like about.html / work/x.html / index.html into
about / work/x / ./ . GitHub Pages serves /about from about.html, so these work as is.
Used by build.py for every page, and runnable on its own over the built site:
    python3 build/cleanurls.py
"""
import os, re, glob

_HREF = re.compile(r'href="((?:https://azrin\.me/)?(?:\.\./|/)?(?:[\w-]+/)*?)([\w-]+)\.html(#[^"]*)?"')

def clean_links(s):
    def rep(m):
        prefix, name, frag = m.group(1), m.group(2), m.group(3) or ''
        if name == 'index':
            url = prefix or './'
        else:
            url = prefix + name
        return f'href="{url}{frag}"'
    return _HREF.sub(rep, s)

def page_url(path):
    """Public URL path for a built file, e.g. work/dakar-2027.html -> work/dakar-2027, index.html -> ''."""
    if path == 'index.html':
        return ''
    return path[:-5] if path.endswith('.html') else path

if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for f in glob.glob(os.path.join(root, '*.html')) + glob.glob(os.path.join(root, 'work', '*.html')):
        rel = os.path.relpath(f, root)
        s = open(f, encoding='utf8').read()
        s2 = clean_links(s)
        # canonical / og:url without .html
        s2 = re.sub(r'(https://azrin\.me/)((?:work/)?[\w-]+)\.html', r'\1\2', s2)
        if s2 != s:
            open(f, 'w', encoding='utf8').write(s2)
    sm = os.path.join(root, 'sitemap.xml')
    if os.path.exists(sm):
        x = open(sm, encoding='utf8').read()
        open(sm, 'w', encoding='utf8').write(re.sub(r'(https://azrin\.me/(?:work/)?[\w-]+)\.html', r'\1', x))
