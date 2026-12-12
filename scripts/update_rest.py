import re, sys
sys.path.insert(0, '/home/claude/gen')
from common import *
P = '/home/claude/czt/project/'

PAL = {'#0B7F52': '#3A7522', '#0B6B4B': '#2B5F1B', '#D9EFE4': '#E3F2DA', '#9BD3B7': '#B7DFA2', '#2A8C66': '#62B33D',
       '#5FD39A': '#7CC95A', '#CFEBDD': '#DCEFD0', '#137553': '#346E22', '#1A7A56': '#447F30', '#0F1E19': '#141A14',
       '#CFF2DF': '#DDF2D1', '#E3F3EA': '#ECF6E5', '#E2F3EA': '#ECF6E5', '#E9F4EE': '#EEF6E9', '#B9CAC3': '#C2CBBE',
       '#A9DDBF': '#B9E0A6', '#3B4A45': '#3C4A3A', '#0D1F19': '#141A14', '#2A3D36': '#2C3B2A', '#D3E6DB': '#D8E8CF',
       '#5E6863': '#5F665C', '#5B6B66': '#5C6A58', '#EEF3F0': '#F0F4EE', '#EEF1EF': '#EFF2EE', '#E8F0EC': '#EAF1E6',
       '#DCE3DF': '#DEE4DB', '#B9D9C6': '#C3DDB4', '#B5BDB9': '#B7BDB4', '#9FB3AB': '#A6B4A0', '#8E9893': '#90988C',
       '#6FA88C': '#7DAE66', '#6B7A75': '#6D7A69', '#2A302D': '#1A1E1A'}
def pal(s):
    for a, b in PAL.items():
        s = re.sub(re.escape(a), b, s, flags=re.I)
    return s

IMG = {'4ea4ff084b824c3a9d88b084f00ffaea': I['lab_pilot'], '0c07802e6212956639ff8e156e128de5': I['mica_roll'], '3c4faafdaa80c1456722f3e7ffbdc181': I['sport_rolls']}

LI = '<li style="padding: 18px 0; border-bottom: 1px solid #E1E1E1; display: flex; justify-content: space-between; gap: 16px; font-size: 15px"><span><b>{b}</b> · {t}</span><span style="color: #0B7F52; white-space: nowrap">{d}</span></li>'

LANG = {
 'Main_EN.dc.html': dict(
   kpi=('Manufacturing-stage emissions', '1,189 g/inch', 'Mica tape adhesion · certified test'),
   team=('1 R&amp;D director · 3 research fellows', '7 employees · dedicated R&amp;D department (2026.09)'),
   after_ktl=[('Certified Test (KOTITI)', 'Mica tape adhesion 1,189 g/inch · 3.4× the automaker requirement', '2026.11'),
              ('Patent Application', 'Adhesive composition for mica tape (high adhesion)', '2026.11')],
   sport=('Body-temperature responsive sports tape</span><span style="color: #0B7F52; white-space: nowrap">2026.11', 'Body-temperature responsive sports tape</span><span style="color: #0B7F52; white-space: nowrap">2026.10'),
 ),
 'Main_CN.dc.html': dict(
   kpi=('制造阶段排放量', '1,189 g/inch', '云母胶带粘接力 · 认证检测'),
   team=('研究所所长1名 · 研究委员3名', '员工7名 · 设有研发专职部门（2026.09）'),
   after_ktl=[('认证检测（KOTITI）', '云母胶带粘接力 1,189 g/inch · 为整车厂要求的3.4倍', '2026.11'),
              ('专利申请', '云母胶带用胶粘剂组合物（高粘接）', '2026.11')],
   sport=('体温感应型运动胶带</span><span style="color: #0B7F52; white-space: nowrap">2026.11', '体温感应型运动胶带</span><span style="color: #0B7F52; white-space: nowrap">2026.10'),
 ),
 'Main_JP.dc.html': dict(
   kpi=('製造段階の排出量', '1,189 g/inch', 'マイカテープ粘着力・公認試験'),
   team=('研究所長1名・研究委員3名', '従業員7名・研究開発専担部署を設置（2026.09）'),
   after_ktl=[('公認試験（KOTITI）', 'マイカテープ粘着力 1,189 g/inch・完成車メーカー要求値の3.4倍', '2026.11'),
              ('特許出願', 'マイカテープ用粘着剤組成物（高粘着）', '2026.11')],
   sport=('体温反応型スポーツテープ</span><span style="color: #0B7F52; white-space: nowrap">2026.11', '体温反応型スポーツテープ</span><span style="color: #0B7F52; white-space: nowrap">2026.10'),
 ),
}

for fn, L in LANG.items():
    s = open(P + fn, encoding='utf-8').read()
    old_lbl, val, lbl = L['kpi']
    pat = re.compile(r'−47\.8%(</b><span style="font-size: 14px; color: #D9EFE4">)' + re.escape(old_lbl))
    assert pat.search(s), (fn, 'kpi')
    s = pat.sub(val + r'\g<1>' + lbl, s, count=1)
    assert L['team'][0] in s, (fn, 'team')
    s = s.replace(L['team'][0], L['team'][1])
    assert L['sport'][0] in s, (fn, 'sport')
    s = s.replace(L['sport'][0], L['sport'][1])
    m = re.search(r'<li style="padding: 18px 0;[^>]*><span><b>KTL[^<]*</b>.*?</li>', s)
    assert m, (fn, 'ktl li')
    add = ''.join('\n' + LI.format(b=b, t=t, d=d) for b, t, d in L['after_ktl'])
    s = s[:m.end()] + add + s[m.end():]
    for a, b in IMG.items():
        s = s.replace(a, b)
    s = s.replace('C-ZERO TECH', 'C-ZERO-T')
    s = pal(s)
    open(P + fn, 'w', encoding='utf-8').write(s)
    print(fn, 'ok')

# Sustainability: palette + updated text
s = open(P + 'Sustainability.dc.html', encoding='utf-8').read()
old = '건조로 구간별 열전달 해석으로 저온 공정을 양산 표준 운전조건으로 확정하는 산학 공동 과제를 추진하고 있습니다.'
assert old in s
s = s.replace(old, '국립공주대학교와 함께 건조로 구간별 열전달 · 열유동을 해석해, 건조로 전 구간 온도를 30~40℃ 낮추는 라벨 · 스티커 원단 공정을 양산 표준 운전조건으로 만드는 충남 지역에너지 문제해결 프로젝트를 수행했습니다.')
s = pal(s)
open(P + 'Sustainability.dc.html', 'w', encoding='utf-8').write(s)
print('sust ok')

# Header
h = open(P + 'Header.dc.html', encoding='utf-8').read()
h = re.sub(r'<svg aria-hidden="true" viewBox="0 0 48 48".*?</svg>', f'<img src="{src("logo_c")}" alt="" style="width: 46px; height: 46px; object-fit: contain; flex: none">', h, count=1, flags=re.S)
h = h.replace('<span style="font-family: \'Montserrat\', sans-serif; font-weight: 600; font-size: 11px; letter-spacing: 2.5px; color: #0B6B4B">C-ZERO TECH</span>',
              f'<span style="font-family: \'Montserrat\', sans-serif; font-weight: 600; font-size: 10px; letter-spacing: 1.8px; color: {GT}">CARBON ZERO TECHNOLOGY</span>')
h = h.replace("color: a === k ? '#0B7F52' : '#222222', bar: a === k ? '#0B7F52' : 'transparent'", f"color: a === k ? '{GT}' : '#222222', bar: a === k ? '{G}' : 'transparent'")
h = h.replace("const on = '#0B7F52'", f"const on = '{GT}'")
h = h.replace('background: #0B6B4B"></span>', f'background: {INK}"></span>')
h = h.replace("brand: 'C-ZERO TECH'", "brand: 'C-ZERO-T'")
assert 'C-ZERO TECH' not in h and '#0B' not in h, 'header leftovers'
open(P + 'Header.dc.html', 'w', encoding='utf-8').write(h)
print('header ok')

# Footer
f = open(P + 'Footer.dc.html', encoding='utf-8').read()
f = re.sub(r'<svg aria-hidden="true" viewBox="0 0 48 48".*?</svg>', f'<img src="{src("logo_w")}" alt="" style="width: 38px; height: 38px; object-fit: contain; flex: none">', f, count=1, flags=re.S)
f = f.replace('letter-spacing: 2.5px; color: #5FD39A">C-ZERO TECH</span>', f'letter-spacing: 1.6px; color: {G}">CARBON ZERO TECHNOLOGY</span>')
f = f.replace('C-ZERO TECH Co., Ltd.', 'C-ZERO-T Co., Ltd.')
f = f.replace("brand: 'C-ZERO TECH'", "brand: 'C-ZERO-T'")
f = f.replace("address: '충청남도 천안시 서북구 백석공단5길 6, 3층 에프314호 (백석동, 백석스타비즈지식산업센터)'", "address: '충청남도 천안시 서북구 백석공단5길 6, 3층 F314호 (백석동, 백석스타비즈지식산업센터)'")
f = pal(f)
assert 'C-ZERO TECH' not in f, 'footer leftovers'
open(P + 'Footer.dc.html', 'w', encoding='utf-8').write(f)
print('footer ok')
