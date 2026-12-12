# Shared building blocks for the C-ZERO-T Korean pages
G = '#62B33D'      # brand lime (logo)
GT = '#3A7522'     # accent text / buttons on white
GD = '#2B5F1B'     # deep green background
INK = '#111111'
DARK = '#141A14'
TINT = '#EEF6E9'
GREY = '#F6F7F6'
LINE = '#E1E1E1'
MUTED = '#666666'
BODY = '#555555'
PALE = '#E3F2DA'
MONT = "'Montserrat', sans-serif"

I = {
 'logo_c':'7ef08d863ff62e668b52e09c5d156b01','logo_w':'3378ad5d730e58a89037b20369419595',
 'adh_graph':'290ec56b95c9f0077103e63bfc7184f7','building':'0445c2bc3da3d1ccf2e92c826b2499c7',
 'eq1':'02c495e0c81bf7f7a3f27c7650e9ba52','eq2':'66ff685a254074aa5b3e39c08cc2ff22','eq3':'9a7e5e6fa5da8977ac7c0818533ccd37','eq4':'48d64c2f493c81b52059368711ad11bd','eq5':'222645312b80b35f2618a13be3522564','eq6':'43aa5f19a848cc8b6911b39888b2d443','eq7':'475ef912635528fb008ae006500dd31b','eq8':'ceac2d0d2dc6de78c85a571fe0bca1a0','eq9':'1275d0fa5c34b51cdfda903227940e3e','eq10':'ec1177a586bd74963e07ed901a8a581f','eq11':'4eb193e5299c7cac620c9899a999159f','eq12':'f1e0f72b6f29d2bf834c03e081a20321','eq13':'93370dbe4eee4f9bd0b258678ced5180',
 'ktl':'fcf004210f273a45a0912d7b3bfb7b97','lab_pilot':'5d1e9648638cbbc9ac28f5e70525f6fb',
 'mica_coating':'496192adf1776833f3815750266b82af','mica_diecut':'4353e9b39dff3671f7d3c331c8299d1b','mica_roll':'69ff57a387fd1d9c13cf3ee7e200c59e','mica_sheet':'d40e024973cc5a7fe5e8511374c58496','mica_thick':'7a59deb31edfde950c7353eea074be22',
 'office1':'24750874bd0d5d368300f4241020fc73','office2':'cd64ff497dbbec4ec117ce760424925d','office3':'6bc4f7f872e85702588f1f002ceb9628','office4':'2b202a156a4cd93406a0ca6e46e53dcb',
 'p_bracket':'3c49d4f1b5d434e4550582a6e939b2c8','p_conductive':'0fed320afa90aed6bc24fef0728e4622','p_cover':'830d4b3488a31a3b8503d8c1289af679','p_cover2':'308aacb47c7e29be20c348fbf1421ad9','p_foam':'51f95b6537d761081e63248811289f59','p_frds':'31b59a4af564614a4be0e92b383aa47c','p_heat':'f080002974291ac18f0c2923df1c04b9','p_micafn':'0572528036ec4deda252c2703b4954ca','p_nonwoven':'b1df5690e7dbc1d1bc5da22093343da7','p_odorless':'647b979ba448db1bb3a5d887bc111ce5','p_pcm':'505f5030d3e539bbccafcb47d14e5613','p_removal':'7130cb1470572c77d5336138411aa64b','p_seat':'fa2ddbdae47ab121a97615e0ea4b4af8','p_shade':'2c2025cb72a26ab46181d582ddedbd87','p_superstrong':'b5e29d8d74a40a74a55fe4d5bc4a52c7',
 'process2x':'76761b7cccd83ad6b4dec7074072b341','sport_line':'1978a738ee98b790a111d46bc7a800d7','sport_rolls':'b741c10578ceea0dc24f8a718e7126c9',
 'czt1000':'b5c25c1c7d585535b4f8670a0cc004d4','facility':'d35a34d843e57d0ac104b3cbf9cdb116','weigh':'8ddb26acc2ab523788e22e735bfb8703','r2r':'1750c709a5a3d8940be4bceb505b5348',
 'svg_mica':'0c07802e6212956639ff8e156e128de5','svg_flame':'308eff73e7c9dfb2ee7371348c73d5ee','svg_glass':'65f8ce3b8622629eab573e82fdd6a2d9','svg_foam':'1c51140a1794218533607ff0cebdd5d4','svg_silicone':'c0888e7ddd71e0b0eb7cfd48a4244b9a','svg_label':'d4e38c3b81d87b3e73c7aa2d76855e47','svg_thermal':'59ee824321fe16318ab681d3553ffb53','svg_primer':'d871ccc8f545a65c6711fc8eca5130e7','svg_qd':'1852fec995736e67548c74636140354d','svg_sports':'3c4faafdaa80c1456722f3e7ffbdc181','svg_pail':'c3dc6e5d9e5bb092e13cd24ee517060b','svg_cable':'68a4038634e7dc3cf5500cbed7060cfc',
}

def src(k):
    return '/_blob/' + I[k]

def page(title, active, body, height, css=''):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;500;600;700&family=Noto+Sans+KR:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FFFFFF}}
a{{color:{GT}}}
input,textarea,select{{font:inherit}}
.t{{border-collapse:separate;border-spacing:0;width:100%;font-size:15px}}
.t th,.t td{{border-bottom:1px solid {LINE};padding:15px 16px;text-align:left;vertical-align:top}}
.t thead th{{border-bottom:2px solid {INK};font-weight:700;background:#FFFFFF}}
.t tbody th{{font-weight:500}}
.t tfoot th,.t tfoot td{{border-top:2px solid {INK};border-bottom:none;font-weight:700}}
{css}
</style>
</helmet>
<div style="font-family: 'Noto Sans KR', sans-serif; color: #222222; background: #FFFFFF; min-width: 0">

<dc-import name="Header" active="{active}" hint-size="100%,117px"></dc-import>

{body}

<dc-import name="Footer" hint-size="100%,200px"></dc-import>

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{height}}}}}'>
class Component extends DCLogic {{
renderVals() {{
const s = this.state || {{}};
const m1 = !!s.m1, m2 = !!s.m2;
return {{ m1, m2, c1: m1 ? '⌃' : '⌄', c2: m2 ? '⌃' : '⌄', t1: () => this.setState({{ m1: !m1, m2: false }}), t2: () => this.setState({{ m2: !m2, m1: false }}) }};
}}
}}
</script>
</body>
</html>
'''

def tabs(label, items, active=0):
    out = []
    for i, (h, t) in enumerate(items):
        if i == active:
            out.append(f'<a href="{h}" style="color: {GT}; text-decoration: none; padding: 22px 0; box-shadow: inset 0 -3px 0 {G}">{t}</a>')
        else:
            out.append(f'<a href="{h}" style="color: #777777; text-decoration: none; padding: 22px 0">{t}</a>')
    return f'''<nav aria-label="{label}" style="background: #FFFFFF; border-bottom: 1px solid {LINE}">
<div style="max-width: 1240px; margin: 0 auto; padding: 0 32px; display: flex; flex-wrap: wrap; justify-content: center; gap: 0 44px; font-size: 16px; font-weight: 500">
{chr(10).join(out)}
</div>
</nav>'''

MAIN_MENU = [('회사소개', 'Company.dc.html'), ('제품소개', 'Products.dc.html'), ('생산 · 품질', 'Production.dc.html'), ('기술 · R&amp;D', 'Technology.dc.html'), ('지속가능경영', 'Sustainability.dc.html'), ('고객문의', 'Contact.dc.html')]

def _drop_links(items, current):
    out = []
    for t, h in items:
        on = (t == current)
        col = G if on else '#FFFFFF'
        fw = '700' if on else '400'
        out.append(f'<a href="{h}" style="color: {col}; font-weight: {fw}; text-decoration: none; padding: 12px 28px; font-size: 15px; display: block">{t}</a>')
    return ''.join(out)

def subvisual(en, tag, crumbs, sub_items=None):
    """Location bar under the title: two buttons that open lists below them.
    crumbs = [(main label, href), (sub label, href)]; sub_items = [(label, href)] for the second list."""
    main_label = crumbs[0][0]
    sub_label = crumbs[1][0]
    sub_items = sub_items or [crumbs[1]]
    btn_css = 'width: 100%; background: transparent; border: none; color: #FFFFFF; font: inherit; font-size: 15px; text-align: left; padding: 16px 28px; display: flex; justify-content: space-between; align-items: center; cursor: pointer'
    return f'''<section style="position: relative; background: {GD}; overflow: hidden; color: #FFFFFF">
<svg aria-hidden="true" viewBox="0 0 400 400" style="position: absolute; right: -120px; top: 50%; transform: translateY(-50%); width: 620px; height: 620px"><circle cx="200" cy="200" r="140" fill="none" stroke="#346E22" stroke-width="10"></circle><circle cx="200" cy="200" r="188" fill="none" stroke="#447F30" stroke-width="0.8" stroke-dasharray="2 6"></circle><path d="M300 102 A140 140 0 0 1 338 210" fill="none" stroke="{G}" stroke-width="4" stroke-linecap="round"></path></svg>
<svg aria-hidden="true" viewBox="0 0 400 400" style="position: absolute; left: -160px; top: -160px; width: 440px; height: 440px"><circle cx="200" cy="200" r="140" fill="none" stroke="#346E22" stroke-width="10"></circle></svg>
<div style="position: relative; max-width: 1240px; margin: 0 auto; padding: 84px 32px 72px; display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
<h1 style="margin: 0; font-family: {MONT}; font-weight: 700; font-size: 56px; letter-spacing: 1px">{en}</h1>
<p style="margin: 0; font-family: {MONT}; font-weight: 500; font-size: 14px; letter-spacing: 1.5px; color: #DCEFD0">{tag}</p>
</div>
<div style="position: relative; background: rgba(0, 0, 0, 0.28); display: grid; grid-template-columns: repeat(2, minmax(0, 1fr))">
<div style="border-right: 1px solid rgba(255,255,255,0.18)"><button type="button" onClick="{{{{ t1 }}}}" aria-expanded="{{{{ m1 }}}}" style="{btn_css}">{main_label}<span aria-hidden="true">{{{{c1}}}}</span></button></div>
<div><button type="button" onClick="{{{{ t2 }}}}" aria-expanded="{{{{ m2 }}}}" style="{btn_css}">{sub_label}<span aria-hidden="true">{{{{c2}}}}</span></button></div>
</div>
<sc-if value="{{{{ m1 }}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); background: rgba(0, 0, 0, 0.45)">
<nav aria-label="전체 메뉴" style="padding: 8px 0; border-right: 1px solid rgba(255,255,255,0.18)">{_drop_links(MAIN_MENU, main_label)}</nav>
<div></div>
</div>
</sc-if>
<sc-if value="{{{{ m2 }}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); background: rgba(0, 0, 0, 0.45)">
<div style="border-right: 1px solid rgba(255,255,255,0.18)"></div>
<nav aria-label="이 페이지 메뉴" style="padding: 8px 0">{_drop_links(sub_items, sub_label)}</nav>
</div>
</sc-if>
</section>'''

def intro(en, ko):
    return f'''<section style="background: #FFFFFF">
<div style="max-width: 1100px; margin: 0 auto; padding: 96px 32px 64px; display: flex; flex-direction: column; align-items: center; gap: 32px; text-align: center">
<h2 style="margin: 0; font-family: {MONT}; font-weight: 300; font-size: 40px">{en}</h2>
<p style="margin: 0; font-weight: 700; font-size: 28px; line-height: 1.6; letter-spacing: -0.5px">{ko}</p>
<span aria-hidden="true" style="width: 40px; height: 2px; background: {G}"></span>
</div>
</section>'''

def head(en, ko, desc='', center=False, dark=False):
    al = 'align-items: center; text-align: center; ' if center else ''
    c1 = G if dark else GT
    c2 = '#FFFFFF' if dark else '#222222'
    c3 = '#C9D6C4' if dark else BODY
    d = f'<p style="margin: 6px 0 0; font-size: 17px; line-height: 1.75; color: {c3}; max-width: 760px">{desc}</p>' if desc else ''
    return f'''<div style="display: flex; flex-direction: column; {al}gap: 8px">
<p style="margin: 0; font-family: {MONT}; font-weight: 600; font-size: 15px; letter-spacing: 0.5px; color: {c1}">{en}</p>
<h2 style="margin: 0; font-weight: 700; font-size: 34px; line-height: 1.4; color: {c2}">{ko}</h2>
{d}
</div>'''

def section(sid, bg, inner, pad='112px 32px', maxw=1240, gap=48, color=None):
    idp = f' id="{sid}"' if sid else ''
    col = f'; color: {color}' if color else ''
    return f'''<section{idp} style="background: {bg}{col}">
<div style="max-width: {maxw}px; margin: 0 auto; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px">
{inner}
</div>
</section>'''

def photo(k, alt, h=240, fit='cover', bg='#FFFFFF', extra=''):
    return f'<img src="{src(k)}" alt="{alt}" style="display: block; width: 100%; height: {h}px; object-fit: {fit}; background: {bg}{extra}">'

def chip(t, on=False):
    if on:
        return f'<span style="display: inline-block; padding: 7px 14px; border-radius: 20px; background: {G}; color: {INK}; font-size: 14px; font-weight: 700">{t}</span>'
    return f'<span style="display: inline-block; padding: 7px 14px; border-radius: 20px; background: #FFFFFF; border: 1px solid #D5D5D5; color: #333333; font-size: 14px">{t}</span>'

def badge(t, kind='g'):
    styles = {
        'g': f'background: {G}; color: {INK}',
        'd': f'background: {INK}; color: #FFFFFF',
        'o': f'background: #FFFFFF; color: {GT}; border: 1px solid {GT}',
        'm': 'background: #ECECEC; color: #444444',
    }
    return f'<span style="display: inline-block; flex: none; white-space: nowrap; padding: 4px 10px; border-radius: 4px; font-size: 12px; font-weight: 700; {styles[kind]}">{t}</span>'

def table(head_cells, rows, foot=None, first_th=True, caption=None):
    th = ''.join(f'<th scope="col">{c}</th>' for c in head_cells)
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            if i == 0 and first_th:
                cells.append(f'<th scope="row">{c}</th>')
            else:
                cells.append(f'<td>{c}</td>')
        body.append('<tr>' + ''.join(cells) + '</tr>')
    tf = ''
    if foot:
        tf = '<tfoot><tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(foot)) + '</tr></tfoot>'
    cap = f'<caption style="text-align: left; padding-bottom: 12px; font-weight: 700; font-size: 17px">{caption}</caption>' if caption else ''
    return f'<div style="overflow-x: auto"><table class="t">{cap}<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody>{tf}</table></div>'

def note(t, color='#888888'):
    return f'<p style="margin: 0; font-size: 13px; line-height: 1.7; color: {color}">{t}</p>'

def btn(t, h, kind='g'):
    if kind == 'g':
        return f'<a href="{h}" style="display: inline-block; background: {G}; color: {INK}; text-decoration: none; padding: 15px 32px; border-radius: 30px; font-weight: 700; font-size: 16px">{t}</a>'
    if kind == 'w':
        return f'<a href="{h}" style="display: inline-block; border: 1.5px solid #FFFFFF; color: #FFFFFF; text-decoration: none; padding: 14px 32px; border-radius: 30px; font-weight: 700; font-size: 16px">{t}</a>'
    return f'<a href="{h}" style="display: inline-block; border: 1.5px solid {GT}; color: {GT}; text-decoration: none; padding: 14px 32px; border-radius: 30px; font-weight: 700; font-size: 16px">{t}</a>'

def cta_band(title, desc, buttons):
    return f'''<section style="background: {GD}; color: #FFFFFF">
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 28px">
<div style="display: flex; flex-direction: column; gap: 10px; max-width: 760px">
<h2 style="margin: 0; font-weight: 700; font-size: 30px; line-height: 1.4">{title}</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.7; color: {PALE}">{desc}</p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 12px">{''.join(buttons)}</div>
</div>
</section>'''
