from common import *

TABS = [('#model', '생산 운영 구조'), ('#roles', '역할 분담'), ('#record', '양산 실적 · 준비'), ('#quality', '품질 관리'), ('#plan', '생산 거점 계획')]

def flow_step(no, k, alt, title, sub, own=True, fit='cover'):
    tag = badge('자체', 'g') if own else badge('협력 라인', 'o')
    return f'''<div style="background: #FFFFFF; border: 1px solid {LINE}; display: flex; flex-direction: column; min-width: 0">
{photo(k, alt, 150, fit)}
<div style="padding: 16px 16px 20px; display: flex; flex-direction: column; gap: 8px">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px"><span style="font-family: {MONT}; font-weight: 700; font-size: 15px; color: {GT}">{no}</span>{tag}</div>
<b style="font-size: 17px; line-height: 1.4">{title}</b>
<span style="font-size: 14px; line-height: 1.6; color: {BODY}">{sub}</span>
</div>
</div>'''

model = section('model', '#FFFFFF', head('OPERATING MODEL', '합성은 직접, 코팅은 검증된 라인에서', '제품 성능을 좌우하는 점착 고분자와 배합, 공정 조건, 품질 기준은 씨제로티가 직접 갖고 있습니다. 코팅 · 가공은 협력 라인에서 씨제로티의 조건대로 양산합니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px">
{flow_step('01', 'eq3', '고분자 합성 반응 장치', '고분자 합성', '자체 설계 · 합성 (Pilot 100kg)')}
{flow_step('02', 'weigh', '점착제를 계량하는 모습', '배합 설계 · 기준', '고객 사양별 레시피 · 점도 · 고형분 기준')}
{flow_step('03', 'r2r', '롤투롤 코팅 생산 라인', '코팅 · 건조 · 합지', '씨제로티 공정 조건 (온도 · 속도) 적용', False)}
{flow_step('04', 'mica_diecut', '규격별로 재단한 테이프', '슬리팅 · 타발', '고객 규격 폭 · 형상 가공', False)}
{flow_step('05', 'eq8', '점착력 측정기', '출하 검사', '점착력 · 유지력 · 외관 검사')}
{flow_step('06', 'mica_roll', '출하 준비를 마친 테이프 롤', '고객 납품', '자동차 · 배터리 고객사 직납')}
</div>''')

def role_col(title, items, on=False):
    li = ''.join(f'<li>{i}</li>' for i in items)
    bg = GD if on else GREY
    tc = '#FFFFFF' if on else '#222222'
    sc = PALE if on else BODY
    return f'<div style="flex: 1 1 420px; min-width: 0; background: {bg}; color: {tc}; padding: 36px; display: flex; flex-direction: column; gap: 16px"><h3 style="margin: 0; font-size: 23px">{title}</h3><ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px; font-size: 16px; line-height: 1.65; color: {sc}">{li}</ul></div>'

def why(no, t, d):
    return f'<div style="display: flex; gap: 16px; padding: 22px 0; border-bottom: 1px solid {LINE}"><span style="font-family: {MONT}; font-weight: 700; font-size: 22px; color: {G}">{no}</span><div style="display: flex; flex-direction: column; gap: 4px"><b style="font-size: 18px">{t}</b><span style="font-size: 15px; line-height: 1.65; color: {BODY}">{d}</span></div></div>'

roles = section('roles', GREY.replace('F6F7F6', 'FFFFFF'), head('ROLES', '핵심은 직접 갖고, 설비는 빌려 씁니다') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 16px">
{role_col('씨제로티가 직접 하는 일', ['점착 고분자 설계 · 합성', '배합 레시피와 공정 조건 표준 (건조 온도 · 라인 속도)', '원료 · 공정 · 출하 품질 기준과 검사', '고객 승인 대응 · 기술 지원'], True)}
{role_col('협력 라인이 하는 일', ['코팅 · 열풍 건조 · 합지 · 권취', '슬리팅 · 타발 가공', '씨제로티가 정한 조건 · 기준대로 생산'])}
</div>
<div style="display: flex; flex-direction: column; border-top: 2px solid {INK}">
{why('01', '설비 투자 없이 빠르게 양산', '검증된 협력 라인을 쓰기 때문에 시생산에서 양산까지 걸리는 시간이 짧습니다.')}
{why('02', '소량 다품종 대응', '고객 사양마다 배합과 공정 조건만 바꿔 같은 라인에서 생산합니다.')}
{why('03', '기술은 밖으로 나가지 않습니다', '점착 고분자는 씨제로티가 합성해 공급하므로 핵심 기술이 협력 라인에 남지 않습니다.')}
</div>''')

def rec(k, alt, tag, title, lines):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    return f'''<article style="background: #FFFFFF; border: 1px solid {LINE}; display: flex; flex-direction: column; min-width: 0">
{photo(k, alt, 230)}
<div style="padding: 24px; display: flex; flex-direction: column; gap: 10px">
<span>{badge(tag)}</span>
<h3 style="margin: 0; font-size: 20px; line-height: 1.4">{title}</h3>
<ul style="margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 4px; font-size: 15px; line-height: 1.65; color: {BODY}">{li}</ul>
</div>
</article>'''

record = section('record', GREY, head('PRODUCTION RECORD', '이미 양산 라인에서 만들고 있습니다') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
{rec('mica_coating', '롤투롤 라인에서 코팅 중인 마이카 테이프', '초도 공급', '고점착 마이카 테이프', ['국내 완성차용 초도 12롤 (600대분) 공급', '실차 적용 · 주행 검증 완료', '자체 점착제 + 협력 롤투롤 코팅'])}
{rec('czt1000', '시험생산한 저탄소 라벨테이프 롤', '시험생산', '저탄소 라벨테이프 CZT-1000', ['협력 코팅 라인 시험생산', '같은 라인에서 건조 온도 약 30℃ 낮춰 생산', 'KTL 탄소배출량 산정 기준 제품'])}
{rec('sport_line', '스포츠테이프 원단을 코팅하는 양산 공정', '양산 공정 검증', '스마트 스포츠테이프', ['Pilot 100kg 합성 → 양산 공정 코팅', '시제품 1,200개 제작 · 협력사 성능평가', '2027년 상반기 출시 예정'])}
</div>
<div style="background: #FFFFFF; padding: 26px 28px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px">
<p style="margin: 0; font-size: 18px; font-weight: 700">주요 품목 11종 중 <span style="color: {GT}">6종이 승인 · 양산 준비</span> 단계입니다.</p>
{btn('품목 현황 보기', 'Products.dc.html', 'o')}
</div>''')

def qstage(no, t, items):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return f'<div style="background: #FFFFFF; border-top: 3px solid {G}; padding: 26px 24px; display: flex; flex-direction: column; gap: 10px; min-width: 0"><span style="font-family: {MONT}; font-weight: 700; color: {GT}">{no}</span><b style="font-size: 19px">{t}</b><ul style="margin: 0; padding-left: 18px; font-size: 15px; line-height: 1.7; color: {BODY}">{li}</ul></div>'

def inst(k, n, d):
    return f'<figure style="margin: 0; display: flex; flex-direction: column; gap: 10px; min-width: 0">{photo(k, n, 210)}<figcaption style="display: flex; flex-direction: column; gap: 2px"><b style="font-size: 16px">{n}</b><span style="font-size: 14px; color: {MUTED}">{d}</span></figcaption></figure>'

quality = section('quality', '#FFFFFF', head('QUALITY CONTROL', '협력 라인에서 만들어도 품질은 씨제로티가 봅니다', '원료가 들어올 때, 코팅할 때, 출하할 때 세 번 확인합니다. 품질 기준과 최종 판정은 씨제로티 품질팀이 맡습니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; background: {GREY}; padding: 16px">
{qstage('01', '수입 검사', ['원료 순도 · 수분', '회수 용제 관리 규격 (순도 · 수분 · 산가)'])}
{qstage('02', '공정 검사', ['점착제 점도 · 고형분', '코팅 두께 · 건조 조건'])}
{qstage('03', '출하 검사', ['점착력 · 유지력 · Ball Tack', '외관 · 치수 · 롤 상태'])}
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px">
{inst('office4', '품질관리실', '천안 본사 · 시험 평가 전용 공간')}
{inst('eq3', '합성 반응 장치', '점착 고분자 합성 · 배합 개발')}
{inst('eq8', '점착력 측정기', '180° 박리 점착력 시험')}
{inst('eq12', '내열도 시험기', '유지력 · 내열 시험')}
</div>''')

plan = section('plan', DARK, head('NEXT STEP', '자체 코팅 라인 구축을 검토하고 있습니다', '수요가 커지는 품목부터 직접 생산할 수 있도록 생산 거점을 준비합니다.', dark=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px">
<div style="background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.16); padding: 28px; display: flex; flex-direction: column; gap: 8px"><span style="font-family: {MONT}; font-weight: 700; color: {G}">NOW</span><b style="font-size: 20px">자체 합성 + 협력 생산</b><span style="font-size: 15px; line-height: 1.65; color: #C9D6C4">고분자 · 배합 · 품질은 직접, 코팅 · 가공은 협력 라인</span></div>
<div style="background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.16); padding: 28px; display: flex; flex-direction: column; gap: 8px"><span style="font-family: {MONT}; font-weight: 700; color: {G}">REVIEW</span><b style="font-size: 20px">1,800mm 광폭 코팅 라인</b><span style="font-size: 15px; line-height: 1.65; color: #C9D6C4">용제형 점착 코팅 라인 · 배합 설비 · 슬리팅 설비 사양과 공장 배치 검토 (2026.10)</span></div>
<div style="background: {G}; padding: 28px; display: flex; flex-direction: column; gap: 8px"><span style="font-family: {MONT}; font-weight: 700; color: {INK}">GOAL</span><b style="font-size: 20px; color: {INK}">저탄소 · 리사이클 전용 생산</b><span style="font-size: 15px; line-height: 1.65; color: #1D3A12">저온 건조와 회수 용제 재사용을 처음부터 적용한 생산 거점</span></div>
</div>
{note('자체 코팅 라인은 검토 단계이며, 일정과 규모는 확정되지 않았습니다.', '#9FAE9A')}''', color='#FFFFFF')

body = '\n\n'.join([
 tabs('생산 · 품질 바로가기', TABS),
 subvisual('PRODUCTION &amp; QUALITY', 'IN-HOUSE POLYMERS × PARTNER COATING LINES', [('생산 · 품질', 'Production.dc.html'), ('생산 운영 구조', '#model')], [(t, h) for h, t in TABS]),
 intro('Production', '핵심인 점착 고분자는 직접 합성하고,<br>코팅 · 가공은 검증된 협력 라인에서 양산합니다.'),
 model, roles, record, quality, plan,
 cta_band('양산 조건까지 함께 검토해 드립니다', '필요한 폭 · 길이 · 수량과 납기를 알려주시면 시생산부터 양산 일정까지 안내합니다.', [btn('생산 문의', 'Contact.dc.html'), btn('제품 보기', 'Products.dc.html', 'w')]),
])
open('/home/claude/czt/project/Production.dc.html', 'w', encoding='utf-8').write(page('씨제로티 생산 · 품질', 'production', body, 5600))
print('production ok')
