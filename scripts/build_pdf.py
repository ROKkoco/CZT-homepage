import re, os, sys, asyncio, json
sys.path.insert(0, '/home/claude/gen')
from common import I
from playwright.async_api import async_playwright

P = '/home/claude/czt/project/'
A = '/home/claude/assets/'
OUT = '/home/claude/pdf/'
names = {'logo_c': 'logo_color.png', 'logo_w': 'logo_white.png', 'ktl': 'ktl_cover.jpg'}
idmap = {}
for k, v in I.items():
    for f in [names.get(k, k + '.jpg'), k + '.svg', k + '.png']:
        if os.path.exists(A + f):
            idmap[v] = A + f
            break

def fill(tpl, vals):
    def rep(m):
        key = m.group(1).strip()
        return str(vals.get(key, ''))
    return re.sub(r'\{\{\s*([A-Za-z0-9_.]+)\s*\}\}', rep, tpl)

H = open(P + 'Header.dc.html', encoding='utf-8').read()
H_body = H[H.index('<header '):H.index('</header>') + len('</header>')]
NAV = [('company', '회사소개', 'Company.dc.html'), ('products', '제품소개', 'Products.dc.html'), ('production', '생산 · 품질', 'Production.dc.html'), ('tech', '기술 · R&amp;D', 'Technology.dc.html'), ('esg', '지속가능경영', 'Sustainability.dc.html'), ('contact', '고객문의', 'Contact.dc.html')]

def header_html(active):
    h = H_body
    # menu panel (closed) and the open icon branch go away
    h = re.sub(r'<sc-if value="\{\{ open \}\}" hint-placeholder-val="\{\{ false \}\}">.*?</sc-if>', '', h, flags=re.S)
    h = re.sub(r'<sc-if value="\{\{ closed \}\}" hint-placeholder-val="\{\{ true \}\}">(.*?)</sc-if>', r'\1', h, flags=re.S)
    m = re.search(r'<sc-for list="\{\{items\}\}" as="item" hint-placeholder-count="6">(.*?)</sc-for>', h, re.S)
    item_tpl = m.group(1)
    items = ''.join(fill(item_tpl, {'item.href': href, 'item.label': label, 'item.color': '#3A7522' if k == active else '#222222', 'item.bar': '#62B33D' if k == active else 'transparent'}) for k, label, href in NAV)
    h = h[:m.start()] + items + h[m.end():]
    h = re.sub(r'\s(onClick|aria-expanded)="\{\{[^}]*\}\}"', '', h)
    return fill(h, {'font': "'Noto Sans KR', sans-serif", 'home': 'Main.dc.html', 'brand': '씨제로티', 'ko': '#3A7522', 'en': '#666666', 'zh': '#666666', 'ja': '#666666', 'menuLabel': '전체 메뉴'})

F = open(P + 'Footer.dc.html', encoding='utf-8').read()
F_body = F[F.index('<footer '):F.index('</footer>') + len('</footer>')]
footer_html = fill(F_body, {'font': "'Noto Sans KR', sans-serif", 'brand': '씨제로티', 'privacy': '개인정보처리방침', 'noemail': '이메일무단수집거부', 'contact': '고객문의', 'contactHref': 'Contact.dc.html', 'address': '충청남도 천안시 서북구 백석공단5길 6, 3층 F314호 (백석동, 백석스타비즈지식산업센터)', 'tel': '010-5348-2925', 'bizno': '사업자등록번호 811-88-03235'})

FONT_CSS = """
body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
"""

def build(fn):
    s = open(P + fn, encoding='utf-8').read()
    active = re.search(r'<dc-import name="Header" active="([^"]+)"', s).group(1)
    s = re.sub(r'<script type="text/x-dc".*?</script>', '', s, flags=re.S)
    s = re.sub(r'<script src="./support.js"></script>', '', s)
    s = s.replace('<helmet>', '').replace('</helmet>', '').replace('<x-dc>', '').replace('</x-dc>', '')
    s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>', '', s)
    s = re.sub(r'<dc-import name="Header"[^>]*></dc-import>', header_html(active), s)
    s = re.sub(r'<dc-import name="Footer"[^>]*></dc-import>', footer_html, s)
    # location-bar drop-downs are closed in print
    s = re.sub(r'<sc-if value="\{\{ m[12] \}\}" hint-placeholder-val="\{\{ false \}\}">.*?</sc-if>', '', s, flags=re.S)
    s = re.sub(r'\s(onClick|aria-expanded)="\{\{[^}]*\}\}"', '', s)
    s = s.replace('{{c1}}', '⌄').replace('{{c2}}', '⌄')
    assert '{{' not in s, (fn, re.findall(r'\{\{[^}]*\}\}', s)[:5])
    # fonts installed here: Noto Sans CJK KR stands in for Noto Sans KR (same design family)
    s = s.replace("'Noto Sans KR'", "'Noto Sans KR', 'Noto Sans CJK KR'")
    s = s.replace('</style>', FONT_CSS + '</style>', 1)
    missing = set()
    def img(m):
        i = m.group(1)
        if i in idmap:
            return 'file://' + idmap[i]
        missing.add(i)
        return ''
    s = re.sub(r'/_blob/([0-9a-f]{32})', img, s)
    out = OUT + fn.replace('.dc.html', '.html')
    open(out, 'w', encoding='utf-8').write(s)
    return out, missing

PAGES = [('Main.dc.html', '메인'), ('Company.dc.html', '회사소개'), ('Products.dc.html', '제품소개'), ('Production.dc.html', '생산 · 품질'), ('Technology.dc.html', '기술 · R&D'), ('Sustainability.dc.html', '지속가능경영'), ('Contact.dc.html', '고객문의'), ('Certification.dc.html', '별첨 자료')]

COVER = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>
body{{margin:0;font-family:'Noto Sans CJK KR',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style></head><body>
<div style="width:1440px;height:900px;box-sizing:border-box;background:#2B5F1B;color:#fff;padding:110px 120px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden">
<svg viewBox="0 0 400 400" style="position:absolute;right:-180px;top:50%;transform:translateY(-50%);width:860px;height:860px" aria-hidden="true"><circle cx="200" cy="200" r="140" fill="none" stroke="#346E22" stroke-width="10"></circle><circle cx="200" cy="200" r="188" fill="none" stroke="#447F30" stroke-width="0.8" stroke-dasharray="2 6"></circle><path d="M300 102 A140 140 0 0 1 338 210" fill="none" stroke="#62B33D" stroke-width="4" stroke-linecap="round"></path></svg>
<div style="position:relative;display:flex;align-items:center;gap:18px"><img src="file://{A}logo_white.png" style="width:72px;height:72px;object-fit:contain"><span style="display:flex;flex-direction:column;line-height:1.15"><b style="font-size:30px">씨제로티</b><span style="font-family:Montserrat,sans-serif;font-weight:600;font-size:13px;letter-spacing:2px;color:#62B33D">CARBON ZERO TECHNOLOGY</span></span></div>
<div style="position:relative;display:flex;flex-direction:column;gap:18px">
<span style="font-family:Montserrat,sans-serif;font-weight:600;font-size:18px;letter-spacing:3px;color:#DCEFD0">HOMEPAGE DRAFT</span>
<h1 style="margin:0;font-size:64px;line-height:1.25;letter-spacing:-1px">홈페이지 시안</h1>
<p style="margin:0;font-size:22px;line-height:1.7;color:#E3F2DA">탄소를 줄인 테이프에서, 다시 쓰는 테이프로</p>
</div>
<div style="position:relative;display:flex;justify-content:space-between;align-items:flex-end;gap:40px">
<ol style="margin:0;padding-left:22px;columns:2;column-gap:60px;font-size:17px;line-height:2;color:#E3F2DA">{''.join(f'<li>{t}</li>' for _, t in PAGES)}</ol>
<span style="font-family:Montserrat,sans-serif;font-size:15px;color:#DCEFD0;white-space:nowrap">2026. 12 · ㈜씨제로티</span>
</div>
</div></body></html>"""

async def main():
    open(OUT + 'cover.html', 'w', encoding='utf-8').write(COVER)
    files = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        await pg.emulate_media(media='screen')
        await pg.goto('file://' + OUT + 'cover.html')
        await pg.wait_for_timeout(400)
        await pg.pdf(path=OUT + '00_cover.pdf', width='1440px', height='900px', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
        files.append(OUT + '00_cover.pdf')
        for n, (fn, t) in enumerate(PAGES, 1):
            html, missing = build(fn)
            await pg.goto('file://' + html)
            await pg.wait_for_timeout(800)
            h = await pg.evaluate('Math.ceil(document.documentElement.scrollHeight)')
            out = OUT + f'{n:02d}.pdf'
            await pg.pdf(path=out, width='1440px', height=f'{h + 2}px', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
            files.append(out)
            print(fn, h, 'missing images:', len(missing))
        await b.close()
    from pypdf import PdfWriter
    w = PdfWriter()
    for f in files:
        w.append(f)
    w.add_metadata({'/Title': '씨제로티 홈페이지 시안', '/Author': '㈜씨제로티'})
    final = OUT + '씨제로티 홈페이지 시안.pdf'
    with open(final, 'wb') as fh:
        w.write(fh)
    print('wrote', final, os.path.getsize(final))

asyncio.run(main())
