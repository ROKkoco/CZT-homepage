from common import *

ICON = {
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2"></rect><path d="M10.5 18.5h3"></path>',
 'tv': '<rect x="2.5" y="4" width="19" height="12.5" rx="1.5"></rect><path d="M8 20.5h8M12 16.5v4"></path>',
 'car': '<path d="M4 15.5l1.6-5.2A2 2 0 0 1 7.5 9h9a2 2 0 0 1 1.9 1.3L20 15.5"></path><rect x="3" y="15.5" width="18" height="4" rx="1"></rect><circle cx="7.5" cy="19.5" r="1.5"></circle><circle cx="16.5" cy="19.5" r="1.5"></circle>',
 'battery': '<rect x="3" y="7" width="16" height="10" rx="1.5"></rect><path d="M21 10.5v3M10.5 9l-2 3.2h3.5l-2 3.3"></path>',
 'care': '<rect x="3" y="8" width="18" height="8" rx="4" transform="rotate(-35 12 12)"></rect><path d="M10 10.5l3.5 3.5M12.2 9.6l.01 0M14.4 11.8l.01 0M9.6 12.2l.01 0M11.8 14.4l.01 0"></path>',
}
def icon(k, color=GT, size=30):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" style="width: {size}px; height: {size}px; flex: none" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'

hero = f'''<section style="position: relative; background: {GD}; overflow: hidden; color: #FFFFFF">
<svg aria-hidden="true" viewBox="0 0 400 400" style="position: absolute; left: 50%; top: 46%; transform: translate(-50%, -50%); width: 980px; height: 980px">
<defs><marker id="mh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{G}"></path></marker></defs>
<circle cx="200" cy="200" r="188" fill="none" stroke="#447F30" stroke-width="0.6" stroke-dasharray="2 6"></circle>
<circle cx="200" cy="200" r="140" fill="none" stroke="#346E22" stroke-width="10"></circle>
<path d="M247.9 68.4 A140 140 0 0 1 331.6 152.1" fill="none" stroke="{G}" stroke-width="3" stroke-linecap="round" marker-end="url(#mh)"></path>
<path d="M331.6 247.9 A140 140 0 0 1 247.9 331.6" fill="none" stroke="{G}" stroke-width="3" stroke-linecap="round" marker-end="url(#mh)"></path>
<path d="M152.1 331.6 A140 140 0 0 1 68.4 247.9" fill="none" stroke="{G}" stroke-width="3" stroke-linecap="round" marker-end="url(#mh)"></path>
<path d="M68.4 152.1 A140 140 0 0 1 152.1 68.4" fill="none" stroke="{G}" stroke-width="3" stroke-linecap="round" marker-end="url(#mh)"></path>
</svg>
<div style="position: relative; max-width: 1240px; margin: 0 auto; padding: 140px 32px 170px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
<img src="{src('logo_w')}" alt="" style="width: 88px; height: 88px; object-fit: contain">
<p style="margin: 0; font-family: {MONT}; font-weight: 700; font-size: 60px; line-height: 1.05; letter-spacing: 1px">CARBON ZERO TECHNOLOGY</p>
<p style="margin: 0; font-family: {MONT}; font-weight: 500; font-size: 15px; letter-spacing: 2px; color: #DCEFD0">YOUR RELIABLE PARTNER FOR INNOVATION</p>
<h1 style="margin: 14px 0 0; font-weight: 700; font-size: 40px; line-height: 1.4; letter-spacing: -1px">탄소를 줄인 테이프에서, 다시 쓰는 테이프로</h1>
<p style="margin: 0; font-size: 18px; line-height: 1.75; color: {PALE}; max-width: 760px">고분자 합성부터 기능성 테이프 · 필름까지 직접 만드는 부품소재기업, 씨제로티입니다.</p>
<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-top: 12px">
{btn('제품 보기', 'Products.dc.html')}
{btn('샘플 · 투자 문의', '#contact', 'w')}
</div>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: rgba(0, 0, 0, 0.3)">
<div style="max-width: 1440px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr))">
<div style="padding: 18px 28px; border-right: 1px solid rgba(255,255,255,0.18); display: flex; align-items: baseline; gap: 12px"><b style="font-family: {MONT}; font-size: 22px; color: #FFFFFF">−23.7%</b><span style="font-size: 14px; color: {PALE}">제품 탄소배출량 · KTL</span></div>
<div style="padding: 18px 28px; border-right: 1px solid rgba(255,255,255,0.18); display: flex; align-items: baseline; gap: 12px"><b style="font-family: {MONT}; font-size: 22px; color: #FFFFFF">1,189 g/inch</b><span style="font-size: 14px; color: {PALE}">마이카 점착력 · 공인시험</span></div>
<div style="padding: 18px 28px; border-right: 1px solid rgba(255,255,255,0.18); display: flex; align-items: baseline; gap: 12px"><b style="font-family: {MONT}; font-size: 22px; color: #FFFFFF">6건</b><span style="font-size: 14px; color: {PALE}">특허 등록 2 · 출원 4</span></div>
<div style="padding: 18px 28px; display: flex; align-items: baseline; gap: 12px"><b style="font-family: {MONT}; font-size: 22px; color: #FFFFFF">6종</b><span style="font-size: 14px; color: {PALE}">승인 · 양산 준비 품목</span></div>
</div>
</div>
</section>'''

statement = f'''<section style="background: #FFFFFF">
<div style="max-width: 1100px; margin: 0 auto; padding: 110px 32px 90px; display: flex; flex-direction: column; align-items: center; gap: 40px; text-align: center">
<h2 style="margin: 0; font-family: {MONT}; font-weight: 300; font-size: 42px; color: #222222">Greener C-ZERO</h2>
<p style="margin: 0; font-weight: 700; font-size: 30px; line-height: 1.6; letter-spacing: -0.5px">원천소재부터 직접 합성하기 때문에<br>테이프를 만드는 방식 자체를 바꿀 수 있습니다.<br><span style="color: {GT}">용제는 줄이고, 온도는 낮추고, 버려지던 용제는 다시 씁니다.</span></p>
<span aria-hidden="true" style="width: 40px; height: 2px; background: {G}"></span>
</div>
</section>'''

def biz(no, k, alt, title, lines, tags, href):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    tg = ' '.join(chip(t) for t in tags)
    return f'''<a href="{href}" style="text-decoration: none; color: #222222; border: 1px solid {LINE}; background: #FFFFFF; display: flex; flex-direction: column; min-width: 0">
{photo(k, alt, 250)}
<div style="padding: 28px 28px 32px; display: flex; flex-direction: column; gap: 14px; flex: 1">
<span style="font-family: {MONT}; font-weight: 700; font-size: 14px; color: {GT}">{no}</span>
<h3 style="margin: 0; font-size: 23px; line-height: 1.4">{title}</h3>
<ul style="margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 6px; font-size: 15px; line-height: 1.65; color: {BODY}">{li}</ul>
<div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: auto; padding-top: 8px">{tg}</div>
</div>
</a>'''

business = section('business', '#FFFFFF', head('CORE BUSINESS', '3대 핵심 사업') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 24px">
{biz('01', 'czt1000', '저탄소 라벨테이프 CZT-1000 롤', '탄소저감 재활용 점착소재', ['고농도 합성 · 저온 건조로 제품 탄소배출 23.7% 감소 (KTL)', '회수 용제를 다시 쓰는 리사이클 테이프로 확장'], ['라벨', '포장테이프', '절연테이프'], 'Products.dc.html')}
{biz('02', 'mica_diecut', '규격별로 재단한 마이카 테이프 시제품 3종', '고점착 마이카 테이프', ['EV 배터리팩 단열 마이카 시트 고정용', '점착력 1,189 g/inch · 완성차 요구 350 g/inch', '국내 완성차 초도 공급 · 실차 주행 검증'], ['EV 배터리', '하네스', '고전압 케이블'], 'Products.dc.html')}
{biz('03', 'sport_rolls', '포장을 마친 스마트 스포츠테이프 완제품', '체온인지 반응형 스마트 스포츠테이프', ['체온에 반응해 붙을 땐 단단히, 뗄 땐 부드럽게', '저취 합성 · 시제품 1,200개 제작', '2027년 상반기 출시 예정'], ['스포츠', '재활', '헬스케어'], 'Products.dc.html')}
</div>''', pad='0 32px 120px')

def proof(org, big, unit, label, sub):
    return f'''<div style="background: #FFFFFF; border-top: 3px solid {G}; padding: 32px 28px; display: flex; flex-direction: column; gap: 10px; min-width: 0">
<span style="font-size: 14px; font-weight: 700; color: {GT}">{org}</span>
<p style="margin: 0; display: flex; align-items: baseline; gap: 6px"><b style="font-family: {MONT}; font-size: 48px; line-height: 1.1; color: #111111">{big}</b><span style="font-family: {MONT}; font-weight: 600; font-size: 18px; color: #333333">{unit}</span></p>
<p style="margin: 0; font-size: 18px; font-weight: 700">{label}</p>
<p style="margin: 0; font-size: 14px; line-height: 1.7; color: {MUTED}">{sub}</p>
</div>'''

verified = section('verified', GREY, head('VERIFIED', '숫자로 확인한 성능', '자체 주장 대신 시험기관과 과제 평가로 확인한 결과만 적었습니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 24px">
{proof('한국산업기술시험원 (KTL)', '−23.7', '%', '제품 탄소배출량', '라벨테이프 100m 기준 161.42 → 123.16 kg CO₂eq<br>KS I ISO 14067 준용 · 2026.11')}
{proof('공인시험기관 (KOTITI)', '1,189', 'g/inch', '마이카 테이프 점착력', '시험법 MS711-12 · 완성차 요구 350 g/inch<br>내후성 85℃ 72h · 내열 150℃ 1h 변형 없음')}
{proof('체온인지 스마트 스포츠테이프', '99', '%', '고분자 전환율', '잔존 유기용제 불검출 · 코팅 점도 3,200cps<br>제품화 과제 최종 실적 · 협력사 성능평가 완료')}
</div>''')

def appl(ic, name, items, hi=False):
    bg = TINT if hi else '#FFFFFF'
    chips = ' '.join(chip(i, hi) for i in items)
    return f'''<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px; padding: 22px 28px; background: {bg}; border-bottom: 1px solid {LINE}">
<div style="width: 210px; display: flex; align-items: center; gap: 14px; font-weight: 700; font-size: 18px">{icon(ic)}{name}</div>
<div style="flex: 1 1 520px; display: flex; flex-wrap: wrap; gap: 8px">{chips}</div>
</div>'''

apps = section('apps', '#FFFFFF', head('APPLICATIONS', '스마트폰부터 EV 배터리까지') + f'''
<div style="border-top: 2px solid {INK}">
{appl('phone', '스마트폰', ['초강접 Tape', '방수 Foam Tape', '방열 Tape', '열압착 Tape', '저유전율 Tape', '전도성 Tape'])}
{appl('tv', '가전 (TV)', ['광학용 Tape', '방열 Tape', '무황변 Tape', '고내열 Tape'])}
{appl('car', '자동차', ['트렁크 커튼 고정용 Tape', 'BTX Free · Low VOC Tape', '시트 부착용 Tape', '브라켓 고정용 Tape'])}
{appl('battery', 'EV 배터리', ['마이카 양면 테이프', '난연 테이프', 'Thermal Pad', '프라이머 코팅'], True)}
{appl('care', 'Cosmetic · Medical', ['마스크 팩 (기능성 팩류)', '리프팅 Tape', '기능성 스포츠 Tape', '메디컬 부직포'])}
</div>
<div style="display: flex; justify-content: center">{btn('전체 제품 보기', 'Products.dc.html', 'o')}</div>''')

def node(t, sub, strong=False):
    if strong:
        return f'<div style="background: {INK}; color: #FFFFFF; padding: 14px 18px; min-width: 130px; text-align: center"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 13px; color: #BFC7BC">{sub}</span></div>'
    return f'<div style="background: #FFFFFF; border: 1px solid #D5D5D5; padding: 14px 18px; min-width: 130px; text-align: center"><b style="display: block; font-size: 16px">{t}</b><span style="font-size: 13px; color: {MUTED}">{sub}</span></div>'
ARR = f'<span aria-hidden="true" style="color: {G}; font-size: 22px; font-weight: 700">→</span>'
def lane(tag, nodes, end, items):
    flow = ARR.join(nodes)
    it = ' '.join(chip(i) for i in items)
    return f'''<div style="background: {GREY}; padding: 28px; display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; align-items: center; gap: 10px">{badge(tag)}<b style="font-size: 20px">{end}</b></div>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">{flow}</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{it}</div>
</div>'''

supply = section('supply', '#FFFFFF', head('SUPPLY CHAIN', '주요 공급망', '고객사별로 공급 경로와 품목을 정리했습니다.') + f'''
<div style="display: flex; flex-direction: column; gap: 16px">
{lane('자동차', [node('㈜씨제로티', '마이카 난연 테이프 제조', True), node('NVH KOREA', '당사 직납처'), node('현대모비스', '모듈 공급'), node('현대자동차 · 기아', '포터 · PV7 적용')], '현대자동차 · 기아', ['Mica 양면테이프 50㎛ · 200㎛', '난연 Tape', '유리섬유-I'])}
{lane('배터리', [node('㈜씨제로티', '배터리 소재 가공', True), node('1차 벤더 · 협력사', '배터리 부품 공급'), node('LG에너지솔루션', '배터리 · ESS')], 'LG에너지솔루션', ['프라이머 가공', 'Thermal Pad', 'ESS 절연 · 방열 테이프'])}
{lane('공공', [node('㈜씨제로티', '보호 · 기능성 테이프 제조', True), node('BNF', '공급 협력사'), node('대한민국 정부', '공공 조달')], '대한민국 정부', ['옥시펜', '실리콘 보호테이프'])}
</div>
{note('이 밖에 스마트폰 · 디스플레이 · 가전 · 화학 분야에 1차 벤더와 협력사를 통해 기능성 테이프를 공급하고 있습니다. 공급 단계(납품 중 · 양산 준비 · 개발)는 제품소개에서 확인할 수 있습니다.')}''')


def ipcol(title, k, items):
    li = ''.join(f'<li style="display: flex; gap: 10px; align-items: baseline">{badge(st, "g" if st == "등록" else ("m" if st == "이전 중" else "o"))}<span>{t}</span></li>' for st, t in items)
    n = len(items)
    return f"""<div style="background: #FFFFFF; border: 1px solid {LINE}; border-top: 3px solid {G}; display: flex; flex-direction: column; min-width: 0">
<div style="padding: 26px 24px 28px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 12px"><b style="font-size: 19px">{title}</b><span style="font-family: {MONT}; font-weight: 700; font-size: 30px; color: {GT}">{n}<span style="font-size: 15px; margin-left: 2px">건</span></span></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; font-size: 14px; line-height: 1.55; color: #333333">{li}</ul>
</div>
</div>"""

coreip = section('ip', '#FFFFFF', head('CORE IP', '주력 제품마다 특허로 지키고 있습니다', '특허 6건 (등록 2 · 출원 4)에 권리 이전 중인 등록특허 1건이 더해집니다.') + f"""
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
{ipcol('탄소저감 재활용 점착소재', 'czt1000', [('등록', '저탄소 배출 공정을 이용한 점착제의 제조방법'), ('이전 중', '저탄소 배출 공정 점착제 (특허 제10-2423152호)'), ('출원', '재활용 용제 기반 탄소 저감 테이프 제조방법')])}
{ipcol('고점착 마이카 테이프', 'mica_diecut', [('출원', '마이카 테이프용 점착제 조성물'), ('출원', '마이카 테이프용 점착제 조성물 (고점착)')])}
{ipcol('체온인지 스마트 스포츠테이프', 'sport_rolls', [('등록', '피부 무자극 점착제 조성물 및 점착시트'), ('출원', '체온감응형 점착제 조성물 및 점착시트')])}
</div>
<div style="display: flex; justify-content: center">{btn('특허 전체 보기 (별첨)', 'Certification.dc.html', 'o')}</div>""")

def pflow(t, sub, own=True):
    bg = INK if own else '#FFFFFF'
    tc = '#FFFFFF' if own else '#222222'
    sc = '#BFC7BC' if own else MUTED
    bd = 'none' if own else f'1.5px dashed {GT}'
    tag = '자체' if own else '협력 라인'
    return f'<div style="flex: 1 1 150px; min-width: 0; background: {bg}; border: {bd}; color: {tc}; padding: 18px 16px; display: flex; flex-direction: column; gap: 6px; text-align: center"><span style="font-size: 12px; font-weight: 700; color: {G if own else GT}">{tag}</span><b style="font-size: 17px">{t}</b><span style="font-size: 13px; color: {sc}">{sub}</span></div>'

production = section('production', GREY, head('PRODUCTION', '합성은 직접, 코팅은 검증된 라인에서', '점착 고분자 · 배합 · 품질 기준은 씨제로티가 직접 갖고, 코팅 · 가공은 협력 라인에서 씨제로티의 조건대로 양산합니다.') + f"""
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">
{pflow('고분자 합성', 'Pilot 100kg')}{ARR}{pflow('배합 설계', '레시피 · 점도 기준')}{ARR}{pflow('코팅 · 가공', '롤투롤 · 슬리팅', False)}{ARR}{pflow('출하 검사', '점착력 · 유지력')}{ARR}{pflow('고객 납품', '자동차 · 배터리')}
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px">
<div style="background: #FFFFFF; padding: 22px 24px; display: flex; flex-direction: column; gap: 4px"><b style="font-size: 17px">마이카 테이프 초도 공급</b><span style="font-size: 14px; color: {BODY}">국내 완성차용 12롤 (600대분) · 실차 검증</span></div>
<div style="background: #FFFFFF; padding: 22px 24px; display: flex; flex-direction: column; gap: 4px"><b style="font-size: 17px">CZT-1000 협력 라인 시험생산</b><span style="font-size: 14px; color: {BODY}">같은 라인에서 건조 온도 약 30℃ 낮춤</span></div>
<div style="background: #FFFFFF; padding: 22px 24px; display: flex; flex-direction: column; gap: 4px"><b style="font-size: 17px">스포츠테이프 양산 공정 검증</b><span style="font-size: 14px; color: {BODY}">시제품 1,200개 · 협력사 성능평가</span></div>
</div>
<div style="display: flex; justify-content: center">{btn('생산 · 품질 보기', 'Production.dc.html', 'o')}</div>""")

def road(tag, title, lines, dark=False):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    bg = G if dark else 'rgba(255,255,255,0.06)'
    tc = INK if dark else '#FFFFFF'
    sc = '#1D3A12' if dark else '#C9D6C4'
    bd = 'none' if dark else '1px solid rgba(255,255,255,0.16)'
    return f'''<div style="background: {bg}; border: {bd}; padding: 30px 28px; display: flex; flex-direction: column; gap: 12px; min-width: 0">
<span style="font-family: {MONT}; font-weight: 700; font-size: 15px; letter-spacing: 1px; color: {tc}">{tag}</span>
<h3 style="margin: 0; font-size: 22px; color: {tc}">{title}</h3>
<ul style="margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 6px; font-size: 15px; line-height: 1.65; color: {sc}">{li}</ul>
</div>'''

roadmap = section('recycle', DARK, head('RECYCLE ROADMAP', '최종 목표는 리사이클 테이프입니다', '', dark=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
{road('NOW', '저탄소 점착소재', ['고형분 28 → 60% 고농도 합성', '건조 온도 약 30℃ 낮춤 · LNG 54% 절감', 'KTL 산정 탄소배출 23.7% 감소'])}
{road('NEXT', '회수 용제 단계 적용', ['설비 세척 → 범용 그레이드 희석 단계부터', '순도 · 수분 · 산가 관리 규격과 비교 검증', '재활용 용제 점착제 특허 출원 (2026.08)'])}
{road('GOAL', '리사이클 테이프', ['범용 그레이드 중합에 회수 용제 적용', 'GR 마크 · 저탄소 인증 추진', '라벨 · 포장 · 절연테이프 시장 진출'], True)}
</div>''', color='#FFFFFF')

def stat(n, u, l):
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 24px 12px"><p style="margin: 0"><b style="font-family: {MONT}; font-size: 44px; color: {GT}">{n}</b><span style="font-size: 18px; font-weight: 700; margin-left: 4px">{u}</span></p><span style="font-size: 15px; color: {MUTED}">{l}</span></div>'

stats = section('', '#FFFFFF', head('C-ZERO IN NUMBERS', '작지만 직접 만드는 회사', '', center=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); border-top: 1px solid {LINE}; border-bottom: 1px solid {LINE}">
{stat('6', '건', '특허 (등록 2 · 출원 4)')}
{stat('4', '건', '2026 정부 R&amp;D · 사업화 과제')}
{stat('13', '종', '연구개발 장비')}
{stat('7', '명', '임직원 (2026.09 기준)')}
</div>
<div style="display: flex; justify-content: center">{btn('회사소개 보기', 'Company.dc.html', 'o')}</div>''', pad='112px 32px 96px')

def need(no, q, a):
    return f'''<div style="display: flex; gap: 18px; padding: 20px 0; border-bottom: 1px solid rgba(255,255,255,0.14)">
<span style="font-family: {MONT}; font-weight: 700; font-size: 16px; color: {G}">{no}</span>
<div style="display: flex; flex-direction: column; gap: 6px"><p style="margin: 0; font-size: 17px; line-height: 1.6; color: #FFFFFF">{q}</p><p style="margin: 0; font-size: 15px; font-weight: 700; color: {G}">→ {a}</p></div>
</div>'''

def field(label, el):
    return f'<label style="display: flex; flex-direction: column; gap: 8px; font-size: 14px; font-weight: 500">{label}{el}</label>'
INP = 'style="height: 48px; box-sizing: border-box; background: #FFFFFF; border: 1px solid #D5D5D5; padding: 0 14px"'

contact = f'''<section id="contact" style="background: {DARK}; color: #FFFFFF">
<div style="max-width: 1240px; margin: 0 auto; padding: 112px 32px; display: flex; flex-wrap: wrap; gap: 56px">
<div style="flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
{head('CONTACT', '붙이기 어려운 곳,<br>씨제로티와 함께 풀겠습니다', '', dark=True)}
<p style="margin: 8px 0 0; font-size: 15px; font-weight: 700; color: #C9D6C4">이런 과제가 있다면</p>
<div>
{need('01', '마이카 시트가 잘 붙지 않아 배터리 열전이 대응이 어렵다', '마이카 테이프 · 고전압 케이블')}
{need('02', '땀 · 체온 변화에 버티고, 뗄 때 아프지 않은 테이프가 필요하다', '체온인지 반응형 스마트 스포츠테이프')}
{need('03', '점착 코팅 공정의 용제와 건조 에너지를 줄이고 싶다', '탄소저감 재활용 점착소재')}
</div>
<dl style="margin: 8px 0 0; display: grid; grid-template-columns: 90px 1fr; gap: 10px 16px; font-size: 15px; color: #DDE5DA">
<dt style="font-family: {MONT}; font-weight: 600; color: {G}">E-MAIL</dt><dd style="margin: 0"><a href="mailto:kbhko@czerotech.com" style="color: #FFFFFF">kbhko@czerotech.com</a></dd>
<dt style="font-family: {MONT}; font-weight: 600; color: {G}">TEL</dt><dd style="margin: 0">010-5348-2925</dd>
<dt style="font-family: {MONT}; font-weight: 600; color: {G}">ADDRESS</dt><dd style="margin: 0; line-height: 1.6">충청남도 천안시 서북구 백석공단5길 6, 3층 F314호 (백석스타비즈지식산업센터)</dd>
</dl>
</div>
<form style="flex: 1 1 520px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; align-content: start; background: #FFFFFF; color: #222222; padding: 36px">
{field('회사명', f'<input type="text" {INP}>')}
{field('담당자', f'<input type="text" {INP}>')}
{field('이메일', f'<input type="email" {INP}>')}
{field('문의 유형', '<select style="height: 48px; box-sizing: border-box; background: #FFFFFF; border: 1px solid #D5D5D5; padding: 0 12px"><option>샘플 평가</option><option>제품 구매</option><option>공동 개발</option><option>투자 · 협력</option><option>기타</option></select>')}
<label style="grid-column: 1 / -1; display: flex; flex-direction: column; gap: 8px; font-size: 14px; font-weight: 500">문의 내용<textarea rows="6" placeholder="용도, 피착재, 필요한 물성을 알려주세요" style="box-sizing: border-box; background: #FFFFFF; border: 1px solid #D5D5D5; padding: 12px 14px; resize: vertical"></textarea></label>
<button type="button" style="grid-column: 1 / -1; justify-self: center; height: 54px; padding: 0 48px; background: {G}; color: {INK}; border: none; border-radius: 28px; font-weight: 700; font-size: 16px; cursor: pointer">문의 보내기</button>
</form>
</div>
</section>'''

body = '\n\n'.join([hero, statement, business, coreip, verified, production, apps, supply, roadmap, contact])
open('/home/claude/czt/project/Main.dc.html', 'w', encoding='utf-8').write(page('씨제로티 메인', 'home', body, 6200))
print('main ok')
