from common import *

TABS = [('#core', '핵심 기술'), ('#carbon', '탄소저감'), ('#mica', '마이카 점착'), ('#sport', '체온감응 점착'), ('#recycle', '리사이클'), ('#pipeline', '개발 현황')]

def art(no, k, alt, en, title, lines, foot, rev=False, fit='cover'):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    order = 'flex-direction: row-reverse; ' if rev else ''
    return f'''<article style="display: flex; flex-wrap: wrap; {order}gap: 48px; align-items: center">
<div style="flex: 1 1 520px; min-width: 0"><img src="{src(k)}" alt="{alt}" style="display: block; width: 100%; height: 330px; object-fit: {fit}; background: #FFFFFF"></div>
<div style="flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<p style="margin: 0; font-family: {MONT}; font-weight: 700; font-size: 15px; color: {GT}">{no} · {en}</p>
<h3 style="margin: 0; font-size: 28px; line-height: 1.4">{title}</h3>
<ul style="margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 8px; font-size: 16px; line-height: 1.7; color: {BODY}">{li}</ul>
<p style="margin: 6px 0 0; display: inline-flex; align-self: flex-start; background: {TINT}; color: {GT}; font-weight: 700; font-size: 15px; padding: 8px 14px">{foot}</p>
</div>
</article>'''

core = section('core', '#FFFFFF', head('CORE TECHNOLOGY', '설비가 아니라 소재와 공정을 바꿉니다', '세 가지 기술은 따로 쓰이지 않습니다. 고농도 합성으로 용제를 줄이면 저온 건조가 가능해지고, 그 용제를 회수해 다시 쓰는 단계로 이어집니다.') + f'''
<div style="display: flex; flex-direction: column; gap: 72px">
{art('01', 'lab_pilot', '저탄소 중합을 실험실 규모에서 파일럿 규모로 키운 반응기 사진', 'REDUCE', '고농도 고분자 합성', ['반응물을 한 번에 넣는 방식 대신 시간 차를 두고 순차 희석 투입', '분자량과 점도를 따로 제어해 고농도에서도 코팅 가능한 점도 유지', 'Lab · Pilot 합성 검증 완료'], '점착제 고형분 28% → 60%', fit='contain')}
{art('02', 'r2r', '롤투롤 코팅 생산 라인', 'LOWER', '저온 건조 시스템', ['증발시킬 용제가 줄어 같은 코팅 라인을 더 낮은 온도로 운전', '설비 교체 없이 배합과 온도 설정만 변경', '종이 기재 과건조가 줄어 컬 보정 공정도 함께 감소'], '건조 연료(LNG) 100m당 20.84 → 9.52㎥', True)}
{art('03', 'facility', '저탄소 점착제 생산 설비', 'LOOP BACK', '재활용 용제 기반 고분자 합성', ['건조 중 증발한 용제를 회수 · 정제해 다시 합성에 투입', '품질 영향이 작은 범용 그레이드부터 단계적으로 적용', '특허 출원 10-2026-0151325 (2026.08)'], '소각되던 용제 → 순환 자원')}
</div>''')

ZONES = [('1구간', 100, 60), ('2구간', 120, 80), ('3구간', 140, 100), ('4구간', 110, 80), ('5구간', 90, 60)]
def zone_chart():
    rows = []
    for z, a, b in ZONES:
        rows.append(f'''<div style="display: grid; grid-template-columns: 56px 1fr; gap: 12px; align-items: center">
<span style="font-size: 14px; font-weight: 700">{z}</span>
<div style="display: flex; flex-direction: column; gap: 4px">
<div style="display: flex; align-items: center; gap: 8px"><span style="height: 16px; width: {a/150*100:.1f}%; background: #A8A8A8"></span><span style="font-family: {MONT}; font-size: 13px; color: {MUTED}">{a}℃</span></div>
<div style="display: flex; align-items: center; gap: 8px"><span style="height: 16px; width: {b/150*100:.1f}%; background: {G}"></span><span style="font-family: {MONT}; font-size: 13px; font-weight: 700; color: {GT}">{b}℃</span></div>
</div>
</div>''')
    return f'''<figure style="margin: 0; background: #FFFFFF; padding: 28px; display: flex; flex-direction: column; gap: 16px">
<figcaption style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px"><b style="font-size: 18px">건조로 5개 구간 온도</b><span style="display: flex; gap: 14px; font-size: 13px; color: {MUTED}"><span><span aria-hidden="true" style="display: inline-block; width: 10px; height: 10px; background: #A8A8A8; margin-right: 5px"></span>현재</span><span><span aria-hidden="true" style="display: inline-block; width: 10px; height: 10px; background: {G}; margin-right: 5px"></span>개발 목표</span></span></figcaption>
{''.join(rows)}
<p style="margin: 4px 0 0; font-size: 14px; color: {BODY}">전 구간 <b style="color: {GT}">30~40℃ 낮춤</b> · 140℃급 → 100℃급이면 히트펌프 · 폐열 같은 비화석 열원도 쓸 수 있습니다.</p>
</figure>'''

def appr(name, how, limit, us=False):
    bg = G if us else '#FFFFFF'
    return f'<div style="background: {bg}; border: 1px solid {"transparent" if us else LINE}; padding: 22px; display: flex; flex-direction: column; gap: 8px; min-width: 0"><b style="font-size: 17px">{name}</b><p style="margin: 0; font-size: 14px; line-height: 1.65; color: {"#1D3A12" if us else BODY}">{how}</p><p style="margin: 0; font-size: 13px; line-height: 1.6; color: {"#1D3A12" if us else "#888888"}">{limit}</p></div>'

carbon = section('carbon', GREY, head('LOW-CARBON PROCESS', '에너지는 건조로에서 나갑니다', '점착 코팅 공정은 배합 → 코팅 → 열풍 건조 → 합지 → 권취 순서이고, 에너지 대부분을 건조로가 씁니다. 원인은 설비가 아니라 점착제 조성, 즉 용제의 양(65~80%)과 끓는점(톨루엔 110℃)입니다.') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 24px">
<div style="flex: 1 1 520px; min-width: 0">{zone_chart()}</div>
<div style="flex: 1 1 520px; min-width: 0; background: #FFFFFF; padding: 28px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: baseline; justify-content: space-between; flex-wrap: wrap; gap: 8px"><b style="font-size: 18px">KTL이 산정한 제품 탄소배출량</b><span style="font-family: {MONT}; font-weight: 700; font-size: 30px; color: {GT}">−23.7%</span></div>
{table(['단계', '기존 제품', 'CZT-1000', '저감률'], [['제조 전 <span style="font-size: 13px; color: #888888">원료 · 수송</span>', '81.52', '77.20', '5.3%'], ['제조 <span style="font-size: 13px; color: #888888">전기 · LNG</span>', '70.71', '36.92', '<b style="color: ' + GT + '">47.8%</b>'], ['폐기 <span style="font-size: 13px; color: #888888">공정 폐기물</span>', '9.19', '9.04', '1.6%']], ['합계', '161.42', '123.16', '23.7%'])}
{note('단위 kg CO₂eq / 100m (폭 1.08m). 한국산업기술시험원 시험성적서 26-077261-01-1 (2026.11.26). KS I ISO 14067 준용, Cradle-to-Gate. 시험생산 기준이며 연속 양산 시 달라질 수 있습니다.')}
</div>
</div>
<h3 style="margin: 24px 0 0; font-size: 24px">용제를 없애지 않고, 양과 끓는점을 함께 낮춥니다</h3>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px">
{appr('핫멜트 · UV 경화', '용제 없이 100% 고형분 수지 사용', '고온 용융 유지에 별도 열에너지 · 용도 제한')}
{appr('무용제 에멀션', '물을 매체로 써서 용제 배제', '물의 증발잠열이 커 건조 에너지 부담 · 종이 기재 컬')}
{appr('수성 아크릴', '수성 분산액으로 전환', '내수 · 내한 · 강접 물성 한계 · 조습 공정 추가')}
{appr('씨제로티 방식', '용제형 아크릴의 점착력 · 내열 · 가공성은 그대로, 용제의 양과 끓는점만 낮춤', '수성 전환이 어려운 용도에도 기존 라인 그대로 적용', True)}
</div>
<div style="background: #FFFFFF; padding: 8px 24px">
{table(['구분', '현재', '개발 목표'], [
 ['배합 구조', '아크릴 폴리머 25~30 / 용제 70', '아크릴 폴리머 60 / 용제 40'],
 ['휘발분', '65~80%', '40%'],
 ['주 휘발물질', '톨루엔 (110℃) · 에틸아세테이트 (78℃)', '아세톤 (56℃) · 알코올 (64~76℃) · 에틸아세테이트 (78℃)'],
 ['건조로 온도', '100 / 120 / 140 / 110 / 90℃', '60 / 80 / 100 / 80 / 60℃'],
 ['라인 속도', '10~18', '25~35'],
], caption='라벨 · 스티커 원단 개발 목표 (충남 지역에너지 문제해결 프로젝트)')}
</div>
<div style="background: #FFFFFF; padding: 8px 24px">
{table(['항목', '목표', '검증 방법'], [
 ['점착제 고형분 (NVM)', '55% 이상', '건조감량법 (KS M ISO 3251)'],
 ['배합 내 휘발분', '45% 이하', '배합 산출 · 실측 대조'],
 ['탄소 감축량', '20 ± 5%', 'ISO 14067'],
 ['건조로 연료 절감률', '40% 이상', '건조로 연료 유량계 실측'],
 ['점착력 (SUS, 24hr)', '800 gf/25mm 이상', 'KS A 1107'],
 ['유지력 (상온, 500g)', '24 hr 이상', 'KS A 1108'],
], caption='정량 목표 — 에너지는 줄이고 점착 물성은 현행 등급 이상')}
</div>''')

def bar(label, v, color, strong=False, sub=''):
    w = v / 1300 * 100
    vc = GT if strong else '#333333'
    return f'''<div style="display: grid; grid-template-columns: 190px 1fr; gap: 16px; align-items: center">
<div style="display: flex; flex-direction: column"><span style="font-size: 15px; font-weight: 700">{label}</span><span style="font-size: 12px; color: #888888">{sub}</span></div>
<div style="display: flex; align-items: center; gap: 10px"><span style="height: 26px; width: {w:.1f}%; background: {color}"></span><b style="font-family: {MONT}; font-size: {20 if strong else 16}px; color: {vc}; white-space: nowrap">{v:,}</b></div>
</div>'''

def layer(t, bg, tc='#222222', h=34):
    return f'<div style="height: {h}px; background: {bg}; color: {tc}; display: flex; align-items: center; padding: 0 16px; font-size: 14px; font-weight: 500">{t}</div>'

def ph(k, alt, cap):
    return f'<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; min-width: 0">{photo(k, alt, 230)}<figcaption style="font-size: 14px; color: {BODY}">{cap}</figcaption></figure>'

mica = section('mica', '#FFFFFF', head('MICA ADHESION', '완성차 요구치의 3배가 넘는 점착력', '전기차 열폭주 지연 요구가 길어지면서, 배터리팩 단열 마이카 시트는 주행 진동 속에서도 제자리에 붙어 있어야 합니다. 마이카는 표면이 거칠어 붙이기 어려운 소재입니다.') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 40px">
<figure style="flex: 1 1 600px; min-width: 0; margin: 0; display: flex; flex-direction: column; gap: 16px">
<figcaption style="font-weight: 700; font-size: 18px">마이카 시트 180° 박리 점착력 (g/inch)</figcaption>
{bar('기존 완성차 요구', 200, '#CFCFCF')}
{bar('변경 완성차 요구', 350, '#A8A8A8', sub='MS711-12 TYPE A1')}
{bar('당사 기존 제품', 600, '#9CCB85', sub='자사 180° Peel Test')}
{bar('고점착 마이카 테이프', 1189, G, True, '공인시험 · 2026.11')}
<p style="margin: 6px 0 0; font-size: 15px; color: {BODY}">변경 요구치 350 g/inch 대비 <b style="color: {GT}">약 3.4배</b>, 개발 목표 700 g/inch 대비 170%</p>
</figure>
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<b style="font-size: 18px">제품 구조 · CZT-200</b>
<div style="display: flex; flex-direction: column; gap: 3px; border: 1px solid {LINE}; padding: 14px">
{layer('이형지 (Release Liner)', '#F1F1F1')}
{layer('점착제 (Acrylic PSA)', TINT, GT, 26)}
{layer('마이카 + 부직포 기재', '#C9A77C', '#3A2A12', 46)}
{layer('점착제 (Acrylic PSA)', TINT, GT, 26)}
{layer('이형지 (Release Liner)', '#F1F1F1')}
</div>
<p style="margin: 0; font-size: 15px; color: {BODY}">총 두께 150㎛ ±10% · 유효폭 1,060mm 이상 · 품번 CZT-200 / CZT-200A</p>
</div>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px">
{ph('mica_coating', '롤투롤 라인에서 마이카 테이프를 코팅하는 모습', '롤투롤 코팅 공정')}
{ph('mica_sheet', '마이카 테이프 시제품 원단', '시제품 원단')}
{ph('mica_roll', '감아 놓은 마이카 테이프 완성 롤', '완성 롤')}
{ph('mica_diecut', '규격별로 재단한 마이카 테이프 3종', '규격별 Die-cut 3종')}
</div>
{table(['시험 항목', '시험 조건', '결과', '목표'], [
 ['점착력 (180° 박리)', 'MS711-12 · 300mm/min · 폭 25mm', '<b style="color: ' + GT + '">1,189 g/inch</b> (1.17 kgf/25mm)', '700 g/inch 이상'],
 ['두께', 'MS711-12', '163㎛', '150㎛ ±10%'],
 ['내후성', '85℃ × 72h', '변형 없음', '이상 없음'],
 ['내열 유지력', '150℃ × 1h', '변형 없음', '이상 없음'],
 ['저온 특성 (Tg)', 'DSC · KS M ISO 11357-2', '−60 ~ −55℃', '−55℃ 이하'],
])}
{note('KOTITI 시험연구원 시험성적서 (2026.11.20 발행) · 유리전이온도는 단국대학교 산학협력단 시험 (2026.11.27 발행). −40℃ 환경에서도 점착층이 고무 상태를 유지합니다.')}''')

def feat(t, d):
    return f'<div style="display: flex; flex-direction: column; gap: 6px; padding: 18px 0; border-bottom: 1px solid {LINE}"><b style="font-size: 17px">{t}</b><span style="font-size: 15px; line-height: 1.65; color: {BODY}">{d}</span></div>'

sport = section('sport', GREY, head('BODY-TEMPERATURE ADHESION', '체온에 반응하는 점착', '강한 접착력과 피부 저자극은 서로 부딪히는 성능이었습니다. 유리전이온도(Tg)를 두 단계로 설계해 사용 중에는 단단히 붙고, 뗄 때는 부드럽게 떨어지도록 했습니다.') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 40px">
<figure style="flex: 1 1 520px; min-width: 0; margin: 0; background: #FFFFFF; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<img src="{src('adh_graph')}" alt="시간과 온도에 따라 부착력이 강해졌다가 제거 시 약해지는 그래프" style="display: block; width: 100%; height: auto">
<figcaption style="font-size: 14px; color: {MUTED}">시간 · 온도에 따른 부착력 변화 (개념도)</figcaption>
</figure>
<div style="flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column">
{feat('2중 Tg 체온 반응 점착', '사용 중 체온에 반응해 접착력이 올라가고, 제거할 때는 부드럽게 떨어집니다.')}
{feat('저취 고분자 합성', 'BPO 개시제를 적용해 스포츠테이프 특유의 악취를 줄였습니다.')}
{feat('천연 로진 기반 소재', '피부에 닿는 제품이라 천연 유래 점착 부여제를 씁니다.')}
</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 24px">
<div style="flex: 1 1 520px; min-width: 0; background: #FFFFFF; padding: 8px 24px">
{table(['주요 사양', '목표', '최종 실적'], [
 ['고분자 전환율', '99% 이상', '<b style="color: ' + GT + '">99%</b>'],
 ['잔존 유기용제', '100ppm 이하', '<b style="color: ' + GT + '">불검출</b>'],
 ['코팅 점도', '2,000 ~ 4,000cps', '3,200cps'],
 ['고형분', '37 ~ 43%', '38%'],
 ['시제품', '1,000개 이상', '1,200개'],
], caption='창업진흥원 제품화 올인원팩 최종 실적 (2026.11)')}
{note('협력사 성능평가: 잔류물 양호 · 연속 타발성 우수 · 악취 없음 · 피부 부착성 · 탈착성 우수')}
</div>
<div style="flex: 1 1 520px; min-width: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px">
{ph('sport_line', '스포츠테이프 원단을 코팅하는 양산 공정', '최종 양산 공정')}
{ph('sport_rolls', '포장을 마친 스포츠테이프 완제품', '완제품')}
</div>
</div>''')

def rstep(n, t, d, last=False):
    bg = G if last else 'rgba(255,255,255,0.06)'
    tc = INK if last else '#FFFFFF'
    dc = '#1D3A12' if last else '#C9D6C4'
    return f'<div style="background: {bg}; border: {"none" if last else "1px solid rgba(255,255,255,0.16)"}; padding: 26px 24px; display: flex; flex-direction: column; gap: 10px; min-width: 0"><span style="width: 34px; height: 34px; border-radius: 50%; background: {INK if last else G}; color: {"#FFFFFF" if last else INK}; display: flex; align-items: center; justify-content: center; font-family: {MONT}; font-weight: 700">{n}</span><b style="font-size: 18px; color: {tc}">{t}</b><span style="font-size: 14px; line-height: 1.65; color: {dc}">{d}</span></div>'

recycle = section('recycle', DARK, head('RECYCLE ROADMAP', '회수 용제는 검증을 거쳐<br>한 단계씩 넓힙니다', '회수 용제에는 수분 · 잔류 단량체 · 다른 용제가 섞일 수 있어 품질 영향이 작은 곳부터 씁니다. 각 단계는 관리 규격과 비교 시험을 통과해야 다음으로 넘어갑니다.', dark=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px">
{rstep(1, '설비 · 배관 세척', '제품 접촉 전 신품 용제로 최종 헹굼')}
{rstep(2, '범용 그레이드 희석', '중합 후 희석 단계 · 순도 · 수분 · 산가 기준 충족 시')}
{rstep(3, '관리 규격 · 비교 검증', 'GC 순도 · KF 수분 · 산가 · 색도 관리, 신품 대비 비교 중합')}
{rstep(4, '범용 그레이드 중합', '고객 승인 후 리사이클 테이프 양산 · GR 마크 인증', True)}
</div>
{note('광학 · 전자 · 의료용 그레이드는 확대 대상에서 빼고 신품 용제만 씁니다.', '#9FAE9A')}''', color='#FFFFFF')

def pipe(tag, kind, title, desc):
    return f'<div style="border: 1px solid {LINE}; padding: 26px; display: flex; flex-direction: column; gap: 10px; min-width: 0"><span>{badge(tag, kind)}</span><b style="font-size: 18px; line-height: 1.45">{title}</b><span style="font-size: 15px; line-height: 1.65; color: {BODY}">{desc}</span></div>'

pipeline = section('pipeline', '#FFFFFF', head('R&amp;D PIPELINE', '다음 제품을 준비하고 있습니다') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px">
{pipe('정부과제 수행 중', 'd', 'POSS 기반 고점착 Self-Curing 마이카 난연 테이프', '중소기업기술정보진흥원 디딤돌 과제 · 2027.12까지')}
{pipe('출시 준비', 'g', '체온인지 반응형 스마트 스포츠테이프', '스포츠팀 · 재활병원 시범 적용 후 2027년 상반기 정식 출시 목표')}
{pipe('개발', 'o', '리사이클 테이프', '회수 용제를 범용 그레이드 중합에 적용 · GR 마크 인증 추진')}
{pipe('개발', 'o', '마이카 고전압 케이블 소재', '전기차 · 소방 · 방산용 · 중국 전기차 시장 진출 추진')}
{pipe('사양 협의', 'm', 'ESS 절연 · 방열 비대칭 양면 테이프', 'PP | PET 23㎛ | Al 구조 · 목표 PP면 점착력 1,500 gf/inch 이상')}
{pipe('산학 협력', 'm', '에너지 절감형 라벨 · 스티커 원단', '국립공주대학교와 건조로 열유동 해석 · 양산 표준 운전조건 확정')}
</div>''')

body = '\n\n'.join([
 tabs('기술 바로가기', TABS),
 subvisual('TECHNOLOGY', 'MATERIAL × PROCESS INNOVATION', [('기술 · R&amp;D', 'Technology.dc.html'), ('핵심 기술', '#core')], [(t, h) for h, t in TABS]),
 intro('Core Technology', '소재(고분자 합성)와 공정(테이프 가공)을 함께 바꿔<br>탄소는 줄이고 성능은 지킵니다.'),
 core, carbon, mica, sport, recycle, pipeline,
 cta_band('우리 공정에도 적용할 수 있을까요?', '피착재, 코팅 방식, 필요한 물성을 알려주시면 시생산 샘플로 함께 검토합니다.', [btn('기술 문의', 'Contact.dc.html'), btn('제품 보기', 'Products.dc.html', 'w')]),
])
open('/home/claude/czt/project/Technology.dc.html', 'w', encoding='utf-8').write(page('씨제로티 기술 · R&amp;D', 'tech', body, 9000))
print('tech ok')
