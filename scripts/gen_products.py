from common import *

TABS = [('#flagship', '주력 제품'), ('#lowcarbon', '저탄소 · 리사이클'), ('#ev', 'EV 배터리 · 자동차'), ('#mobile', '스마트폰 · 전자'), ('#life', '스포츠 · 생활'), ('#status', '품목 현황'), ('#sample', '샘플 평가')]

RECYCLE_SVG = f'''<svg role="img" aria-label="회수 화살표가 감싼 테이프 롤 그림" viewBox="0 0 320 240" style="display: block; width: 100%; height: 250px; background: {TINT}">
<defs><marker id="rca" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{GT}"></path></marker></defs>
<circle cx="160" cy="120" r="92" fill="none" stroke="{G}" stroke-width="6" stroke-dasharray="120 24" marker-end="url(#rca)"></circle>
<ellipse cx="160" cy="120" rx="58" ry="58" fill="#FFFFFF" stroke="#CFCFCF" stroke-width="2"></ellipse>
<ellipse cx="160" cy="120" rx="24" ry="24" fill="{TINT}" stroke="#BDBDBD" stroke-width="2"></ellipse>
<path d="M210 150 L282 178 L278 196 L204 168 z" fill="#FFFFFF" stroke="#CFCFCF" stroke-width="2"></path>
<text x="160" y="226" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="13" font-weight="700" fill="{GT}">RECYCLE TAPE</text>
</svg>'''

def stage(s):
    m = {'양산 준비': 'g', '개발': 'o', '협의': 'm', '신사업': 'd', '공급 실적': 'g', 'KTL': 'g', '최종 목표': 'd', '제품군': 'm'}
    return badge(s, m.get(s, 'm'))

def card(img, alt, name, lines, tags=(), fit='contain', h=190, svg=None):
    pic = svg if svg else photo(img, alt, h, fit)
    li = ''.join(f'<li>{l}</li>' for l in lines)
    tg = ' '.join(stage(t) for t in tags)
    return f'''<article style="background: #FFFFFF; border: 1px solid {LINE}; display: flex; flex-direction: column; min-width: 0">
<div style="border-bottom: 1px solid {LINE}">{pic}</div>
<div style="padding: 18px 20px 22px; display: flex; flex-direction: column; gap: 8px; flex: 1">
<div style="display: flex; flex-wrap: wrap; gap: 6px; min-height: 22px">{tg}</div>
<h3 style="margin: 0; font-size: 18px; line-height: 1.45">{name}</h3>
<ul style="margin: 0; padding-left: 16px; display: flex; flex-direction: column; gap: 3px; font-size: 14px; line-height: 1.6; color: {BODY}">{li}</ul>
</div>
</article>'''

def textile(name):
    return f'<div role="img" aria-label="{name} 제품 이미지 준비 중" style="height: 190px; background: {GREY}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px"><img src="{src("logo_c")}" alt="" style="width: 44px; height: 44px; object-fit: contain; opacity: 0.5"><span style="font-size: 13px; color: #888888">이미지 준비 중</span></div>'

def grid(cards, minw=260):
    return f'<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax({minw}px, 1fr)); gap: 16px">{"".join(cards)}</div>'

def big(img, alt, tag, name, desc, specs, svg=None):
    pic = svg if svg else photo(img, alt, 250, 'cover')
    dl = ''.join(f'<dt style="color: {MUTED}">{a}</dt><dd style="margin: 0; font-weight: 500">{b}</dd>' for a, b in specs)
    return f'''<article style="background: #FFFFFF; border: 1px solid {LINE}; display: flex; flex-direction: column; min-width: 0">
{pic}
<div style="padding: 24px 24px 28px; display: flex; flex-direction: column; gap: 12px; flex: 1">
<span>{stage(tag)}</span>
<h3 style="margin: 0; font-size: 22px; line-height: 1.4">{name}</h3>
<p style="margin: 0; font-size: 15px; line-height: 1.7; color: {BODY}">{desc}</p>
<dl style="margin: auto 0 0; padding-top: 14px; border-top: 1px solid {LINE}; display: grid; grid-template-columns: 96px 1fr; gap: 6px 12px; font-size: 14px">{dl}</dl>
</div>
</article>'''


def spec_sheet(k, alt, tag, name, lead, specs, apps, pats, prod, rev=False):
    dl = ''.join(f'<dt style="color: {MUTED}; padding: 10px 0; border-bottom: 1px solid {LINE}">{a}</dt><dd style="margin: 0; padding: 10px 0; border-bottom: 1px solid {LINE}; font-weight: 500">{b}</dd>' for a, b in specs)
    ap = ' '.join(chip(a) for a in apps)
    pt = ''.join(f'<li>{x}</li>' for x in pats)
    order = 'flex-direction: row-reverse; ' if rev else ''
    return f'''<article style="display: flex; flex-wrap: wrap; {order}gap: 40px; background: #FFFFFF; border: 1px solid {LINE}; padding: 32px">
<div style="flex: 1 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<img src="{src(k)}" alt="{alt}" style="display: block; width: 100%; height: 360px; object-fit: cover; background: #FFFFFF">
<div style="background: {GREY}; padding: 18px 20px; display: flex; flex-direction: column; gap: 8px">
<b style="font-size: 15px; color: {GT}">관련 특허</b>
<ul style="margin: 0; padding-left: 18px; font-size: 14px; line-height: 1.7; color: #333333">{pt}</ul>
</div>
</div>
<div style="flex: 1 1 480px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<span>{badge(tag)}</span>
<h3 style="margin: 0; font-size: 28px; line-height: 1.35">{name}</h3>
<p style="margin: 0; font-size: 16px; line-height: 1.75; color: {BODY}">{lead}</p>
<dl style="margin: 4px 0 0; display: grid; grid-template-columns: 130px 1fr; border-top: 2px solid {INK}; font-size: 15px">{dl}</dl>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{ap}</div>
<p style="margin: 4px 0 0; font-size: 14px; color: {MUTED}"><b style="color: {GT}">생산</b> {prod}</p>
</div>
</article>'''

flagship = section('flagship', GREY, head('FLAGSHIP PRODUCTS', '주력 제품 3종', '씨제로티가 직접 합성한 점착 고분자로 만드는 대표 제품입니다. 각 제품은 특허로 보호하고 있습니다.') + f'''
<div style="display: flex; flex-direction: column; gap: 24px">
{spec_sheet('mica_coating', '코팅 라인에서 생산 중인 고점착 마이카 테이프', '초도 공급 · 양산 준비', '고점착 마이카 테이프 CZT-200', 'EV 배터리팩의 단열 마이카 시트를 주행 진동 속에서도 제자리에 붙여 두는 양면 테이프입니다. 표면이 거친 마이카에도 완성차 요구치의 3배가 넘게 붙습니다.', [('구조', '이형지 / 점착제 / 마이카 + 부직포 / 점착제 / 이형지'), ('두께 · 폭', '150㎛ ±10% · 유효폭 1,060mm 이상'), ('점착력', '<b style="color: ' + GT + '">1,189 g/inch</b> (완성차 요구 350 g/inch)'), ('내후 · 내열', '85℃ × 72h, 150℃ × 1h 변형 없음'), ('저온 특성', 'Tg −60 ~ −55℃'), ('공급', '국내 완성차 초도 12롤 (600대분) · 실차 검증')], ['EV 배터리팩', '하네스 · 전장', '고전압 케이블'], ['출원 10-2026-0046511 · 마이카 테이프용 점착제 조성물', '출원 10-2026-0237045 · 마이카 테이프용 점착제 조성물 (고점착)'], '자체 합성 점착제 + 협력 롤투롤 코팅 · 자체 출하 검사')}
{spec_sheet('czt1000', '저탄소 라벨테이프 CZT-1000 롤', 'KTL 탄소배출 −23.7%', '저탄소 라벨테이프 CZT-1000', '고형분을 두 배로 높인 점착제와 저온 건조로 만든 라벨테이프입니다. 같은 성능을 더 적은 에너지로 만들고, 다음 단계는 회수 용제를 다시 쓰는 리사이클 테이프입니다.', [('구성', 'PET 필름 + 저탄소 점착제 + 이형지'), ('탄소배출', '<b style="color: ' + GT + '">161.42 → 123.16</b> kg CO₂eq/100m (KTL)'), ('제조 단계', '배출량 47.8% 감소 · LNG 54% 절감'), ('점착제 고형분', '28% → 60%'), ('건조 온도', '같은 라인에서 약 30℃ 낮춤'), ('다음 단계', '리사이클 테이프 · GR 마크 추진')], ['라벨 · 스티커', '포장테이프', '절연테이프'], ['등록 10-2022-0033134 · 저탄소 배출 공정을 이용한 점착제의 제조방법', '등록 특허 제10-2423152호 · 저탄소 배출 공정 점착제 (권리 이전 중)', '출원 10-2026-0151325 · 재활용 용제 기반 탄소 저감 테이프 제조방법'], '자체 합성 점착제 + 협력 코팅 라인 시험생산', True)}
{spec_sheet('sport_rolls', '포장을 마친 스마트 스포츠테이프 완제품', "'27 상반기 출시", '체온인지 반응형 스마트 스포츠테이프', '유리전이온도(Tg)를 두 단계로 설계해 체온에서는 단단히 붙고, 뗄 때는 부드럽게 떨어집니다. 스포츠테이프 특유의 냄새도 줄였습니다.', [('점착 설계', '2중 Tg 체온 반응 점착'), ('저취', 'BPO 개시제 적용 · 천연 로진 기반'), ('고분자 전환율', '<b style="color: ' + GT + '">99%</b> · 잔존 유기용제 불검출'), ('코팅 물성', '점도 3,200cps · 고형분 38%'), ('시제품', '1,200개 제작 · 협력사 성능평가 완료'), ('출시', '2027년 상반기 목표')], ['스포츠', '재활', '헬스케어'], ['등록 특허 제10-2207590호 · 피부 무자극 점착제 조성물 및 점착시트', '출원 10-2026-0189235 · 체온감응형 점착제 조성물 및 점착시트'], 'Pilot 100kg 합성 → 협력 양산 공정 코팅')}
</div>''')

lowcarbon = section('lowcarbon', '#FFFFFF', head('LOW-CARBON &amp; RECYCLE', '저탄소 · 리사이클 점착소재', 'CZT-1000과 같은 공정으로 만드는 점착제와 원단입니다. 최종적으로 회수 용제를 다시 쓰는 리사이클 테이프로 갑니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
{big('weigh', '저탄소 점착제를 계량하는 모습', '양산 준비', '저탄소 점착제 CZT-T5', '자체 합성한 아크릴 점착제입니다. 고형분을 높여 건조에 드는 에너지를 줄입니다.', [('형태', '용제형 아크릴 점착제'), ('고형분', '최대 60%'), ('자료', 'SDS 제공')])}
{big('', '', '개발', '탄소저감 라벨 · 스티커 원단', '저비점 용제와 저온 건조로 바꾼 라벨 원단입니다. 충남 지역에너지 과제로 양산 운전조건을 만들고 있습니다.', [('목표', '고형분 55%↑ · 휘발분 45%↓'), ('에너지', '건조로 연료 40% 이상 절감'), ('물성', '점착력 800 gf/25mm 이상')], svg=photo('svg_label', '라벨 원단 롤 그림', 250, 'cover'))}
{big('', '', '최종 목표', '리사이클 테이프', '건조 공정에서 회수한 용제를 정제해 다시 합성에 쓰는 테이프입니다. 범용 그레이드부터 적용합니다.', [('특허', '출원 10-2026-0151325'), ('인증', 'GR 마크 · 저탄소 인증 추진'), ('시장', '라벨 · 포장 · 절연테이프')], svg=RECYCLE_SVG)}
</div>''')

ev = section('ev', GREY, head('EV BATTERY &amp; AUTOMOTIVE', 'EV 배터리 · 자동차', '배터리팩 단열 · 난연 소재와 인체에 무해한 BTX Free 자동차용 테이프를 만듭니다.') + grid([
 card('mica_coating', '코팅 라인에서 생산 중인 마이카 테이프 롤', 'Mica 양면테이프 50㎛ · 200㎛', ['국내 완성차 초도 12롤(600대분) 공급', '실차 적용 · 주행 검증 완료', "양산 목표 '26.09 · '26.12"], ['양산 준비', '공급 실적'], 'cover'),
 card('mica_sheet', '마이카 기능성 테이프 원단', '마이카 기능성 테이프', ['뛰어난 난연성 · 고점착성', '배터리 단열소재 · 하네스 · 전장용']),
 card('svg_flame', '난연 테이프 그림', '난연 Tape', ['절연 · 난연용 점착 테이프', "양산 목표 '26.12"], ['개발'], 'cover'),
 card('svg_glass', '유리섬유 테이프 그림', '유리섬유-I', ['유리섬유 기재 보강 테이프', "양산 목표 '26.09"], ['양산 준비'], 'cover'),
 card('svg_primer', '배터리용 프라이머 코팅 그림', '배터리용 난연소재 표면코팅제 (프라이머)', ['Die Cutting 작업성 · 내열 · 내화학 우수', '다양한 기재에 뛰어난 부착력', "양산 목표 '26.12"], ['양산 준비'], 'cover'),
 card('svg_thermal', '배터리 방열 패드 그림', 'Thermal Pad', ['배터리 · ESS 셀 · 모듈 방열', "양산 목표 '27.02"], ['개발'], 'cover'),
 card('p_shade', '차광용 양면 테이프', '차광용 양면 테이프', ['BTX Free · 수평 방향 차광성 우수', '칙소성 우수 · 작업성 좋음']),
 card('p_seat', '자동차 시트 부착 테이프', '자동차 시트 부착 테이프', ['Green Tape (BTX Free) · 뛰어난 유연성', '다양한 기재에 우수한 점착력']),
 card('p_bracket', '브라켓 고정용 테이프', '브라켓 고정용 테이프', ['Green Tape (BTX Free) · 뛰어난 유연성', '고점착성 · 난연성 부여 가능']),
 card('svg_cable', '마이카 고전압 케이블 단면 그림', '마이카 고전압 케이블 소재', ['전기차 · 소방 · 방산용', '중국 전기차 시장 진출 추진'], ['개발'], 'cover'),
]))

mobile = section('mobile', '#FFFFFF', head('MOBILE &amp; ELECTRONICS', '스마트폰 · 전자', '휴대폰의 방수 · 방열 · 전자부품용 테이프와 디스플레이 · 반도체 코팅 소재입니다.') + grid([
 card('p_foam', '방수 내충격 Foam 양면 테이프', '방수 · 내충격 Foam 양면 테이프', ['Green Tape (Toluene Free)', '고점착 · 방수 · 내진동 · 내충격']),
 card('p_conductive', '도전성 테이프', '도전성 테이프', ['MD · TD 방향 전도성 (저항 0.5Ω 이하)', '경시 변화에 따른 특성 저하 없음']),
 card('p_frds', '난연 양면 테이프', '난연 양면 테이프', ['Green Tape (BTX Free)', '뛰어난 난연성 · 고점착성']),
 card('p_pcm', 'Thermal PCM 패드', 'Thermal · PCM Pad', ['우수한 열전도성']),
 card('p_superstrong', '초강접 테이프', '초강접 테이프', ['부착 초기 재작업성과 강한 점착력', '일정 시간 뒤 완전 고화']),
 card('p_heat', '방열 테이프', '방열 테이프', ['MD · TD 방향 우수한 전도성', '점착력 · 내열성 · Die Cutting 작업성']),
 card('p_nonwoven', '부직포 양면 테이프', '부직포 양면 테이프', ['기재가 부직포인 양면 테이프']),
 card('svg_foam', 'Foam 테이프용 점착제 그림', 'Foam PSA 점착제', ['모바일 Foam 테이프용 점착제', '자체 고분자 합성'], (), 'cover'),
 card('svg_qd', 'QD 필름 코팅 그림', 'QD 필름 코팅', ['디스플레이용 양자점 필름 코팅', "Turnkey 양산 협의 · '26.11"], ['협의'], 'cover'),
 card('p_cover2', '릴포장 커버테이프와 캐리어테이프 구조 그림', '릴포장 커버테이프 코팅 (반도체)', ['우수한 내열 및 점착성', '우수한 대전성']),
 card('', '', 'Removal 테이프', ['Silicone Removal Tape', 'Acrylic Removal Tape'], svg=textile('Removal 테이프')),
]))

life = section('life', GREY, head('SPORTS · LIFE · PUBLIC', '스포츠 · 생활 · 공공', '피부에 닿는 테이프와 생활 · 공공 조달용 보호 테이프입니다.') + grid([
 card('p_odorless', '무색 무취 양면 테이프', '무색 · 무취 양면 테이프', ['Green Tape (Toluene Free)', '고점착성 · 두께 안정성']),
 card('svg_silicone', '실리콘 보호테이프 그림', '실리콘 보호테이프', ['시트 보호용', "Turnkey 양산 · 양산 목표 '26.09"], ['양산 준비'], 'cover'),
 card('', '', '옥시펜', ['고객사 사양 제품', "양산 목표 '26.10"], ['양산 준비'], svg=textile('옥시펜')),
], 300))

ST = [
 ('1', 'Mica 양면테이프 (50㎛)', '자동차', "'26.09", '양산 준비'),
 ('2', 'Mica 양면테이프 (200㎛)', '자동차', "'26.12", '양산 준비'),
 ('3', '난연 Tape', '자동차', "'26.12", '개발'),
 ('4', '프라이머 가공', '배터리', "'26.12", '양산 준비'),
 ('5', 'Thermal Pad', '배터리 · ESS', "'27.02", '개발'),
 ('6', '유리섬유-I', '고객사 사양', "'26.09", '양산 준비'),
 ('7', '옥시펜', '고객사 사양', "'26.10", '양산 준비'),
 ('8', '실리콘 보호테이프', '시트 보호', "'26.09", '양산 준비'),
 ('9', 'QD 필름 코팅', '전자', "'26.11", '협의'),
 ('10', 'ESG 탄소저감 소재 부품', 'OPP · 라벨 · 절연', '—', '신사업'),
 ('11', '체온감응 스마트테이프', '스포츠 · 지압', "'27 상반기", '신사업'),
]
status = section('status', '#FFFFFF', head('BUSINESS STATUS', '주요 품목 11종 중 6종이 승인 · 양산 준비 단계입니다') + table(['No', '품목', '적용 분야', '양산 목표', '단계'], [[a, b, c, d, stage(e)] for a, b, c, d, e in ST]) + note('2026.08.31 영업 현황 기준 (10 · 11번은 2026.11 현황 반영). 양산 목표 시점은 고객사 일정에 따라 바뀔 수 있습니다.'))

def sstep(n, t, d):
    return f'<div style="background: #FFFFFF; padding: 28px; display: flex; flex-direction: column; gap: 10px; min-width: 0"><span style="font-family: {MONT}; font-weight: 700; font-size: 30px; color: {G}">{n}</span><b style="font-size: 19px">{t}</b><span style="font-size: 15px; line-height: 1.65; color: {BODY}">{d}</span></div>'

sample = section('sample', GREY, head('SAMPLE', '샘플 평가는 이렇게 진행합니다', '', center=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">
{sstep('01', '상담', '용도, 피착재, 면재 · 이형재 조합, 필요한 물성을 확인합니다.')}
{sstep('02', '시생산 샘플', '조건에 맞춰 배합하고 시생산 샘플과 자체 시험 데이터를 드립니다.')}
{sstep('03', '평가 · 양산', '고객사 평가와 승인을 거쳐 양산 조건을 확정합니다.')}
</div>
<div style="display: flex; justify-content: center">{btn('샘플 요청하기', 'Contact.dc.html')}</div>''')

body = '\n\n'.join([
 tabs('제품 바로가기', TABS),
 subvisual('PRODUCTS', 'FUNCTIONAL TAPES &amp; FILMS FROM OUR OWN POLYMERS', [('제품소개', 'Products.dc.html'), ('주력 제품', '#flagship')], [(t, h) for h, t in TABS]),
 intro('Our Products', '원천소재부터 직접 만들기 때문에<br>고객사 사양에 맞춰 배합부터 바꿉니다.'),
 flagship, lowcarbon, ev, mobile, life, status, sample,
])
open('/home/claude/czt/project/Products.dc.html', 'w', encoding='utf-8').write(page('씨제로티 제품소개', 'products', body, 7600))
print('products ok')
