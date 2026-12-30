import sys, os, glob, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import build, page
from playwright.sync_api import sync_playwright
os.makedirs('out', exist_ok=True)
nums = [int(a) for a in sys.argv[1:]] or sorted(int(f[1:3]) for f in glob.glob('d[0-9][0-9].py'))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for n in nums:
        m = importlib.import_module(f'd{n:02d}')
        title, body, key = build(n, dict(parts=m.PARTS))
        base = f'out/de-vao-10-so-{n:02d}'
        open(base + '.html', 'w').write(page(title, body))
        open(base + '-gv.html', 'w').write(page(title + ' (GV)', body, gv=True))
        for suf in ['', '-gv']:
            pg.goto('file://' + os.path.abspath(base + suf + '.html'))
            pg.pdf(path=base + suf + '.pdf', format='A4', prefer_css_page_size=True)
        pg.goto('file://' + os.path.abspath(base + '.html'))
        import subprocess
        pages = subprocess.run(['pdfinfo', base + '.pdf'], capture_output=True, text=True).stdout
        pages = [l for l in pages.splitlines() if l.startswith('Pages')]
        from collections import Counter
        print(n, pages, Counter(k[1] for k in key))
    b.close()
