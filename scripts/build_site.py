"""Static HTML export of the canvas pages (for GitHub / any web host).
Header and Footer components are inlined per page; drop-downs and the menu button are left out."""
import re, os, sys, shutil
sys.path.insert(0, '/home/claude/gen')
from common import I

P = '/home/claude/czt/project/'
A = '/home/claude/assets/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/repo/docs/'
os.makedirs(OUT + 'assets', exist_ok=True)

names = {'logo_c': 'logo_color.png', 'logo_w': 'logo_white.png', 'ktl': 'ktl_cover.jpg'}
idmap = {}
for k, v in I.items():
    for f in [names.get(k, k + '.jpg'), k + '.svg', k + '.png']:
        if os.path.exists(A + f):
            idmap[v] = f
            break

def fill(tpl, vals):
    return re.sub(r'\{\{\s*([A-Za-z0-9_.]+)\s*\}\}', lambda m: str(vals.get(m.group(1).strip(), '')), tpl)

def page_link(h):
    if h == 'Main.dc.html':
        return 'index.html'
    return h.replace('.dc.html', '.html')

H = open(P + 'Header.dc.html', encoding='utf-8').read()
H_body = H[H.index('<header '):H.index('</header>') + len('</header>')]
NAV = {
 'ko': ("'Noto Sans KR', sans-serif", '씨제로티', 'index.html', [('company', '회사소개', 'Company.html'), ('products', '제품소개', 'Products.html'), ('production', '생산 · 품질', 'Production.html'), ('tech', '기술 · R&amp;D', 'Technology.html'), ('esg', '지속가능경영', 'Sustainability.html'), ('contact', '고객문의', 'Contact.html')], '그룹웨어'),
 'en': ("'Noto Sans', sans-serif", 'C-ZERO-T', 'Main_EN.html', [('company', 'Company', '#about'), ('tech', 'Technology', '#tech'), ('products', 'Products', '#products'), ('esg', 'Sustainability', '#esg'), ('contact', 'Contact', '#contact')], 'Groupware'),
 'zh': ("'Noto Sans SC', sans-serif", 'C-ZERO-T', 'Main_CN.html', [('company', '公司介绍', '#about'), ('tech', '核心技术', '#tech'), ('products', '产品介绍', '#products'), ('esg', '可持续发展', '#esg'), ('contact', '联系我们', '#contact')], '协同办公'),
 'ja': ("'Noto Sans JP', sans-serif", 'C-ZERO-T', 'Main_JP.html', [('company', '会社概要', '#about'), ('tech', '技術・R&amp;D', '#tech'), ('products', '製品紹介', '#products'), ('esg', 'サステナビリティ', '#esg'), ('contact', 'お問い合わせ', '#contact')], 'グループウェア'),
}

def header_html(active, lang):
    font, brand, home, items, gw = NAV[lang]
    h = H_body
    h = re.sub(r'<button type="button".*?</button>', '', h, flags=re.S)
    h = re.sub(r'<sc-if value="\{\{ open \}\}" hint-placeholder-val="\{\{ false \}\}">.*?</sc-if>', '', h, flags=re.S)
    m = re.search(r'<sc-for list="\{\{items\}\}" as="item" hint-placeholder-count="6">(.*?)</sc-for>', h, re.S)
    tpl = m.group(1)
    nav = ''.join(fill(tpl, {'item.href': href, 'item.label': label, 'item.color': '#3A7522' if k == active else '#222222', 'item.bar': '#62B33D' if k == active else 'transparent'}) for k, label, href in items)
    h = h[:m.start()] + nav + h[m.end():]
    h = h.replace('padding-left: 40px; min-height: 82px', 'padding: 0 40px; min-height: 82px')
    on, off = '#3A7522', '#666666'
    return fill(h, {'font': font, 'home': home, 'brand': brand, 'gw': gw, 'ko': on if lang == 'ko' else off, 'en': on if lang == 'en' else off, 'zh': on if lang == 'zh' else off, 'ja': on if lang == 'ja' else off})

F = open(P + 'Footer.dc.html', encoding='utf-8').read()
F_body = F[F.index('<footer '):F.index('</footer>') + len('</footer>')]
FV = {}
for lang in ['ko', 'en', 'zh', 'ja']:
    line = re.search(r'\n%s: \{(.*?)\},?\n' % lang, F).group(1)
    FV[lang] = {k: (a if a else b) for k, a, b in re.findall(r"(\w+): (?:'([^']*)'|\"([^\"]*)\")", line)}

def footer_html(lang):
    return fill(F_body, FV[lang])

def build(fn):
    s = open(P + fn, encoding='utf-8').read()
    hm = re.search(r'<dc-import name="Header" active="([^"]+)"(?: lang="([^"]+)")?', s)
    active, lang = hm.group(1), (hm.group(2) or 'ko')
    fm = re.search(r'<dc-import name="Footer"(?: lang="([^"]+)")?', s)
    flang = (fm.group(1) if fm and fm.group(1) else lang)
    s = re.sub(r'<script type="text/x-dc".*?</script>', '', s, flags=re.S)
    s = s.replace('<script src="./support.js"></script>', '<meta name="viewport" content="width=device-width, initial-scale=1">')
    s = s.replace('<helmet>', '').replace('</helmet>', '').replace('<x-dc>', '').replace('</x-dc>', '')
    s = re.sub(r'<dc-import name="Header"[^>]*></dc-import>', header_html(active, lang), s)
    s = re.sub(r'<dc-import name="Footer"[^>]*></dc-import>', footer_html(flang), s)
    s = re.sub(r'<sc-if value="\{\{ m[12] \}\}" hint-placeholder-val="\{\{ false \}\}">.*?</sc-if>', '', s, flags=re.S)
    s = re.sub(r'\s(onClick|aria-expanded)="\{\{[^}]*\}\}"', '', s)
    s = s.replace('{{c1}}', '').replace('{{c2}}', '')
    assert '{{' not in s, (fn, re.findall(r'\{\{[^}]*\}\}', s)[:5])
    used = set()
    def img(m):
        i = m.group(1)
        if i in idmap:
            used.add(idmap[i])
            return 'assets/' + idmap[i]
        return m.group(0)
    s = re.sub(r'/_blob/([0-9a-f]{32})', img, s)
    s = re.sub(r'href="([A-Za-z_]+)\.dc\.html"', lambda m: f'href="{page_link(m.group(1) + ".dc.html")}"', s)
    open(OUT + page_link(fn), 'w', encoding='utf-8').write(s)
    return used

PAGES = ['Main.dc.html', 'Company.dc.html', 'Products.dc.html', 'Production.dc.html', 'Technology.dc.html', 'Sustainability.dc.html', 'Contact.dc.html', 'Certification.dc.html', 'Privacy.dc.html', 'NoEmail.dc.html', 'Main_EN.dc.html', 'Main_CN.dc.html', 'Main_JP.dc.html']
used = set()
for fn in PAGES:
    used |= build(fn)
for f in used:
    shutil.copy(A + f, OUT + 'assets/' + f)
print('pages', len(PAGES), 'assets', len(used))
