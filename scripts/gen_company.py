from common import *

TABS = [('#greeting', '인사말'), ('#vision', '비전'), ('#overview', '회사 개요'), ('#history', '연혁'), ('#org', '조직도'), ('#location', '오시는 길'), ('Certification.dc.html', '별첨 자료')]

greeting = section('greeting', '#FFFFFF', f'''<div style="display: flex; flex-wrap: wrap; gap: 64px">
<div style="flex: 1 1 400px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
{head('CEO GREETINGS', '고객의 NEEDS에<br>먼저 답하는 소재 파트너')}
<img src="{src('building')}" alt="씨제로티가 입주한 백석스타비즈지식산업센터 전경" style="display: block; width: 100%; height: 260px; object-fit: cover">
</div>
<div style="flex: 1 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 20px; font-size: 17px; line-height: 1.85; color: {BODY}">
<p style="margin: 0">당사는 친환경 · 탄소저감 점착기술을 기반으로 설립되었으며, 다양한 첨단 원천 소재기술과 표면코팅을 할 수 있는 제조기술을 보유하고 있습니다.</p>
<p style="margin: 0">경영의 중심에 고객을 두고, 철저한 품질관리 시스템으로 고객만족을 기업 최우선의 가치로 추구하고 있습니다.</p>
<p style="margin: 0">㈜씨제로티는 지치지 않는 열정과 우수한 기술력으로 고객의 NEEDS에 선제적으로 대응하는 최고의 서비스를 제공할 것을 약속드립니다.</p>
<p style="margin: 0">항상 ㈜씨제로티를 아끼고 격려해 주시는 모든 분들께 감사의 마음을 전합니다.</p>
<p style="margin: 12px 0 0; font-weight: 700; font-size: 18px; color: #222222">㈜씨제로티 대표이사</p>
</div>
</div>''')

def step(no, title, items, h, bg, tc, sc):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return f'''<div style="flex: 1 1 260px; min-width: 0; display: flex; flex-direction: column; justify-content: flex-end">
<div style="background: {bg}; color: {tc}; padding: 26px 24px; min-height: {h}px; box-sizing: border-box; display: flex; flex-direction: column; gap: 10px">
<span style="font-family: {MONT}; font-weight: 700; font-size: 14px; letter-spacing: 1px">STEP {no}</span>
<h3 style="margin: 0; font-size: 21px">{title}</h3>
<ul style="margin: 0; padding-left: 18px; font-size: 15px; line-height: 1.7; color: {sc}">{li}</ul>
</div>
</div>'''

def circle(t, bg, tc):
    return f'<div style="width: 150px; height: 150px; border-radius: 50%; background: {bg}; color: {tc}; display: flex; align-items: center; justify-content: center; text-align: center; font-weight: 700; font-size: 18px; line-height: 1.4; flex: none">{t}</div>'

vision = section('vision', GREY, head('VISION', '고객 가치를 최우선하며<br>끊임없이 성장하는 기업', '고객만족과 기술력을 바탕으로 환경 · 제조 · 문화 전반에 걸친 창의적인 혁신을 통해 글로벌 수준의 역량을 확보하고 새로운 미래와 가치를 창출하고자 합니다.') + f'''
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 14px">
<p style="margin: 0; font-family: {MONT}; font-weight: 600; font-size: 13px; letter-spacing: 1px; color: {MUTED}">CORE VALUES</p>
<div style="display: flex; gap: 0">{circle('고객<br>만족', INK, '#FFFFFF')}<div style="margin-left: -18px">{circle('혁신 통한<br>지속성장', G, INK)}</div></div>
</div>
<div style="flex: 1 1 700px; min-width: 0; display: flex; flex-wrap: wrap; align-items: flex-end; gap: 12px">
{step(1, '원가혁신 · 高품질 추구', ['성장기반 확충', '사업역량 강화'], 170, '#FFFFFF', '#222222', BODY)}
{step(2, '신사업 안정화', ['지속성장 체제 구축', '신성장 사업 확대'], 220, INK, '#FFFFFF', '#C9D0C6')}
{step(3, '글로벌 마켓 리더', ['시장주도 사업 달성', '친환경 · 탄소저감 소재 글로벌 진출'], 270, G, INK, '#1D3A12')}
</div>
</div>''')

def ov(dt, dd):
    return f'<dt style="font-weight: 700; padding: 18px 0; border-bottom: 1px solid {LINE}">{dt}</dt><dd style="margin: 0; padding: 18px 0; border-bottom: 1px solid {LINE}; color: #333333; line-height: 1.6">{dd}</dd>'
def kpi(n, u, l):
    return f'<div style="background: {GREY}; padding: 26px 22px; display: flex; flex-direction: column; gap: 6px"><p style="margin: 0"><b style="font-family: {MONT}; font-size: 38px; color: {GT}">{n}</b><span style="font-weight: 700; font-size: 17px; margin-left: 4px">{u}</span></p><span style="font-size: 14px; color: {MUTED}">{l}</span></div>'

overview = section('overview', '#FFFFFF', head('COMPANY OVERVIEW', '회사 개요') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 48px">
<dl style="flex: 1 1 560px; min-width: 0; margin: 0; display: grid; grid-template-columns: 150px 1fr; border-top: 2px solid {INK}; font-size: 16px">
{ov('회사명', '㈜씨제로티 (C-ZERO-T)')}
{ov('설립', '2025년 6월 창업 · 2025년 9월 19일 법인 전환')}
{ov('임직원', '7명 (2026.09 기준) · 연구개발전담부서 운영')}
{ov('자본금', '1억 원 (2026.07 증자)')}
{ov('주요 사업', '탄소저감 점착소재, 마이카 테이프, 기능성 테이프 · 필름, 스마트 스포츠테이프')}
{ov('생산 방식', '고분자 합성 · 배합 설계 · 품질 검사는 자체, 코팅 · 가공은 협력 라인 생산')}
{ov('사업자등록번호', '811-88-03235')}
{ov('소재지', '충청남도 천안시 서북구 백석공단5길 6, 3층 F314호 (백석스타비즈지식산업센터)')}
</dl>
<div style="flex: 1 1 360px; min-width: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; align-content: start">
{kpi('7', '명', '임직원')}
{kpi('1', '억 원', '자본금 (증자 전 1,000만 원)')}
{kpi('6', '건', '특허 등록 2 · 출원 4')}
{kpi('6', '종', '승인 · 양산 준비 품목')}
</div>
</div>''')

HIST = [
 ('2026', [
  ('11', ['고점착 마이카 테이프 공인시험 — 점착력 1,189 g/inch', '마이카 테이프용 점착제 조성물 특허 출원', 'KTL 제품 탄소배출량 시험성적서 발급 (23.7% 감소)', '제품화 올인원팩 과제 최종 평가 — 스포츠테이프 2차 시제품']),
  ('10', ['중국 수요처에 마이카 테이프 평가 샘플 수출', '체온 감응형 점착제 조성물 특허 출원', '국내 수요처에 마이카 테이프 시제품 12롤 공급']),
  ('09', ['e-PBV 배터리팩용 고점착 마이카 테이프 과제 착수 (광주)', '충남 지역에너지 문제해결 프로젝트 착수']),
  ('08', ['재활용 용제를 포함하는 탄소 저감 테이프 제조방법 특허 출원', '스마트 스포츠테이프 1차 시제품 (Pilot 100kg 합성)']),
  ('07', ['자본금 1억 원 증자', '창업성장기술개발사업 (디딤돌) 선정 — 마이카 난연 테이프']),
  ('06', ['창업진흥원 제품화 올인원팩 선정 — 스마트 스포츠테이프']),
  ('03', ['마이카 테이프용 점착제 조성물 특허 출원']),
  ('02', ['연구개발전담부서 설립', '본점 이전 (천안 백석스타비즈지식산업센터)']),
 ]),
 ('2025', [
  ('09', ['주식회사 씨제로티 법인 전환']),
  ('06', ['씨제로티 설립']),
 ]),
]
def hist():
    out = []
    for y, rows in HIST:
        rr = []
        for m, items in rows:
            li = ''.join(f'<li>{i}</li>' for i in items)
            rr.append(f'<div style="display: flex; gap: 24px; padding: 16px 0; border-bottom: 1px solid {LINE}"><span style="width: 44px; flex: none; font-family: {MONT}; font-weight: 700; font-size: 17px; color: {GT}">{m}</span><ul style="margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 4px; font-size: 16px; line-height: 1.6; color: #333333">{li}</ul></div>')
        out.append(f'''<div style="display: flex; flex-wrap: wrap; gap: 24px 48px">
<div style="width: 200px; flex: none"><p style="margin: 0; font-family: {MONT}; font-weight: 700; font-size: 44px; color: #111111">{y}</p></div>
<div style="flex: 1 1 600px; min-width: 0; border-top: 2px solid {INK}">{''.join(rr)}</div>
</div>''')
    return '\n'.join(out)

def phase(tag, title, items, on=False):
    li = ''.join(f'<li>{i}</li>' for i in items)
    bg = G if on else '#FFFFFF'
    return f'<div style="background: {bg}; border: 1px solid {"transparent" if on else LINE}; padding: 24px; display: flex; flex-direction: column; gap: 8px"><span style="font-weight: 700; font-size: 14px; color: {INK if on else GT}">{tag}</span><b style="font-size: 18px">{title}</b><ul style="margin: 0; padding-left: 18px; font-size: 14px; line-height: 1.7; color: {"#1D3A12" if on else BODY}">{li}</ul></div>'

history = section('history', '#FFFFFF', head('HISTORY', '회사 · 연구소 설립에서<br>자동차 · 배터리 소재 공급까지') + hist() + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; margin-top: 8px">
{phase('설립기', '회사 및 연구소 설립', ['씨제로티 설립 · 법인 전환', '연구개발전담부서 설립'])}
{phase('성장기', '자동차 · 배터리용 소재부품 납품', ['마이카 테이프 국내 완성차 초도 공급', '하네스 · 전장용 마이카 테이프', '열폭주 단열소재 · 복합시트', '릴포장 커버테이프 (반도체)', '배터리용 난연 테이프'])}
{phase('도약기', '친환경 · 탄소저감 소재 글로벌 진출', ['글로벌 시장 마이카 테이프 진출', '친환경 기능성 테이프 글로벌 진출', '리사이클 테이프 · GR 마크'], True)}
</div>''', pad='0 32px 112px')

def team(name, roles, rd=False):
    tag = f'<span style="display: block; margin-top: 6px; font-size: 12px; font-weight: 700; color: {INK}; background: {G}; padding: 3px 8px">연구개발전담부서</span>' if rd else ''
    li = ''.join(f'<li>{r}</li>' for r in roles)
    hb = GD if rd else INK
    return f'''<div style="flex: 1 1 200px; min-width: 0; display: flex; flex-direction: column; align-items: stretch; gap: 0">
<span aria-hidden="true" style="align-self: center; width: 1px; height: 28px; background: #999999"></span>
<div style="background: {hb}; color: #FFFFFF; text-align: center; padding: 16px 12px; font-weight: 700; font-size: 17px">{name}{tag}</div>
<ul style="margin: 0; padding: 18px 18px 18px 34px; background: {GREY}; font-size: 15px; line-height: 1.8; color: {BODY}">{li}</ul>
</div>'''

org = section('org', GREY.replace('F6F7F6', 'FFFFFF'), head('ORGANIZATION', '최고를 생산하는 든든한 동반자', '임직원 7명 (2026.09 기준)', center=True) + f'''
<div style="display: flex; flex-direction: column; align-items: center; gap: 0">
<div style="position: relative; display: flex; justify-content: center; width: 100%">
<div style="background: {INK}; color: #FFFFFF; padding: 18px 48px; font-weight: 700; font-size: 19px">대표이사</div>
<div style="position: absolute; left: calc(50% + 150px); top: 50%; transform: translateY(-50%); display: flex; align-items: center; gap: 0"><span aria-hidden="true" style="width: 60px; height: 1px; background: #999999; margin-left: -60px"></span><div style="border: 1px solid #999999; background: #FFFFFF; padding: 10px 28px; font-weight: 700">감사</div></div>
</div>
<span aria-hidden="true" style="width: 1px; height: 28px; background: #999999"></span>
<div style="border: 1px solid {INK}; background: #FFFFFF; padding: 14px 40px; font-weight: 700; font-size: 17px">경영 총괄 본부</div>
<span aria-hidden="true" style="width: 1px; height: 28px; background: #999999"></span>
<div style="width: 100%; max-width: 1000px; border-top: 1px solid #999999"></div>
<div style="width: 100%; max-width: 1060px; display: flex; flex-wrap: wrap; gap: 16px">
{team('경영팀', ['경영 기획', '재무 · 인사'])}
{team('영업팀', ['국내외 영업', '고객 대응'])}
{team('기술연구팀', ['고분자 설계 · 배합', '시험 평가 · 기술 지원'], True)}
{team('품질팀', ['품질 관리', '공정 · 출하 검사'])}
</div>
</div>''')

def room(k, no, name):
    return f'<figure style="margin: 0; display: flex; flex-direction: column; gap: 12px; min-width: 0">{photo(k, f"씨제로티 {name}", 300)}<figcaption style="display: flex; gap: 10px; align-items: baseline"><span style="font-family: {MONT}; font-weight: 700; color: {GT}">{no}</span><b style="font-size: 17px">{name}</b></figcaption></figure>'
EQ = [('eq1','믹서','prep'),('eq2','전자저울','prep'),('eq3','합성 반응 장치','prep'),('eq4','분별 증류기','prep'),('eq5','초음파 세척기','prep'),('eq6','라미네이터','prep'),('eq7','절단기','prep'),
      ('eq8','점착력 측정기','test'),('eq9','Ball Tack 시험기','test'),('eq10','점도 측정기','test'),('eq11','경도계','test'),('eq12','내열도 시험기','test'),('eq13','현미경','test')]
def eq(k, n, kind):
    tag = badge('시료 제조', 'd') if kind == 'prep' else badge('물성 평가')
    return f'<figure style="margin: 0; background: #FFFFFF; border: 1px solid {LINE}; display: flex; flex-direction: column; min-width: 0">{photo(k, n, 150)}<figcaption style="padding: 12px 14px; display: flex; flex-direction: column; gap: 6px"><b style="font-size: 15px">{n}</b><span>{tag}</span></figcaption></figure>'

site = section('site', GREY, head('OFFICE &amp; R&amp;D', '천안 백석에 사무 · 연구 · 품질관리 공간을 갖췄습니다', '2026년 2월 백석스타비즈지식산업센터로 본점을 옮기고, 시료 제조부터 물성 평가까지 할 수 있는 연구 장비를 갖췄습니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px">
{room('office1', '01', '사무실')}
{room('office2', '02', '회의실')}
{room('office3', '03', '연구실')}
{room('office4', '04', '품질관리실')}
</div>
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px; margin-top: 24px">
<h3 style="margin: 0; font-size: 24px">연구개발 장비 <span style="color: {GT}">13종</span></h3>
<span style="font-size: 14px; color: {MUTED}">시료 제조 7종 · 물성 평가 6종</span>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 12px">
{''.join(eq(*e) for e in EQ)}
</div>''')

PAT = [
 ('등록', '특허 제10-2207590호', '생체의료용 고분자를 포함하는 피부 무자극 점착제 조성물 및 이를 이용한 점착시트', '출원 2018.08.06 · 등록 2021.01.20', '스마트 스포츠테이프'),
 ('등록', '10-2022-0033134', '저탄소 배출 공정을 이용한 점착제의 제조방법', '출원 2022.03 · 등록', '탄소저감 점착소재'),
 ('이전', '특허 제10-2423152호', '저탄소 배출 공정 점착제', '권리 이전 진행 중 (양도 절차)', '탄소저감 점착소재'),
 ('출원', '10-2026-0046511', '마이카 테이프용 점착제 조성물', '출원 2026.03.16', '마이카 테이프'),
 ('출원', '10-2026-0151325', '재활용 용제를 포함하는 점착제 조성물을 이용한 탄소 저감 테이프의 제조방법', '출원 2026.08.12', '리사이클 테이프'),
 ('출원', '10-2026-0189235', '체온감응형 점착제 조성물 및 이를 이용한 점착시트', '출원 2026.10.02', '스마트 스포츠테이프'),
 ('출원', '10-2026-0237045', '마이카 테이프용 점착제 조성물 (고점착)', '출원 2026.11.24', '고점착 마이카 테이프'),
]
def pat(st, no, title, date, app):
    b = badge('등록') if st == '등록' else (badge('권리 이전 중', 'm') if st == '이전' else badge('출원', 'o'))
    return f'''<div style="background: #FFFFFF; border: 1px solid {LINE}; padding: 24px; display: flex; flex-direction: column; gap: 10px; min-width: 0">
<div style="display: flex; align-items: center; gap: 10px">{b}<b style="font-family: {MONT}; font-size: 15px">{no}</b></div>
<p style="margin: 0; font-weight: 700; font-size: 16px; line-height: 1.55">{title}</p>
<p style="margin: 0; font-size: 14px; color: {MUTED}">{date}</p>
<p style="margin: auto 0 0; padding-top: 10px; border-top: 1px solid {LINE}; font-size: 14px"><span style="color: {GT}; font-weight: 700">적용</span> {app}</p>
</div>'''

def cert(org, title, sub, state):
    b = {'완료': badge('발급 · 완료'), '수행': badge('수행', 'd'), '추진': badge('추진 중', 'm')}[state]
    return f'<tr><th scope="row">{org}</th><td><b>{title}</b><br><span style="font-size: 14px; color: {MUTED}">{sub}</span></td><td>{b}</td></tr>'

ip = section('ip', '#FFFFFF', head('APPENDIX 1 · PATENTS &amp; TESTS', '특허 6건 (등록 2 · 출원 4)', '여기에 권리 이전을 진행 중인 등록특허 1건이 더해집니다.') + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(270px, 1fr)); gap: 16px">
{''.join(pat(*p) for p in PAT)}
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px; margin-top: 24px">
<figure style="flex: 0 1 300px; margin: 0; display: flex; flex-direction: column; gap: 10px">
<img src="{src('ktl')}" alt="한국산업기술시험원 시험성적서 26-077261-01-1 표지 윗부분" style="display: block; width: 100%; border: 1px solid {LINE}">
<figcaption style="font-size: 13px; color: {MUTED}">KTL 시험성적서 26-077261-01-1 (2026.11.26 발급)</figcaption>
</figure>
<div style="flex: 1 1 600px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<h3 style="margin: 0; font-size: 22px">시험 · 평가 · 인증</h3>
<div style="overflow-x: auto"><table class="t"><thead><tr><th scope="col">기관</th><th scope="col">내용</th><th scope="col">상태</th></tr></thead><tbody>
{cert('한국산업기술시험원 (KTL)', '제품 탄소배출량 시험성적서 26-077261-01-1', '저탄소 라벨테이프 CZT-1000 · 23.7% 감소 · KS I ISO 14067 준용', '완료')}
{cert('KOTITI 시험연구원', '고점착 마이카 테이프 CZT-200 시험성적서', '점착력 1,189 g/inch · 두께 163㎛ · 내후성 · 내열 유지력 · 시험법 MS711-12', '완료')}
{cert('단국대학교 산학협력단', '마이카용 점착제 유리전이온도 (DSC)', 'Tg −60 ~ −55℃ · KS M ISO 11357-2', '완료')}
{cert('기술보증기금', '기술가치평가 (탄소가치평가)', '저탄소 배출공정을 이용한 점착제 및 점착 테이프 제조방법', '추진')}
{cert('환경부', '저탄소 인증 (LCA · ISO 14067)', '탄소저감 재활용 점착소재 · 라벨', '추진')}
{cert('GR 마크', '우수재활용제품 인증', '재활용 용제 기반 점착소재', '추진')}
</tbody></table></div>
{note('시험성적서는 의뢰자가 제출한 시료에 대한 결과입니다. 이 성적서는 KOLAS 인정과 관련이 없습니다.')}
</div>
</div>''')

PRJ = [
 ('창업진흥원', '제품화 올인원팩 (메이커 활성화)', '악취가 없는 체온인지 반응형 스포츠테이프 개발', '2026.06.24 ~ 2026.11.30', '완료'),
 ('중소기업기술정보진흥원', '창업성장기술개발사업 (디딤돌)', 'POSS 기반 고점착 Self-Curing 마이카 난연 테이프', '2026.07.01 ~ 2027.12.31', '수행'),
 ('충남테크노파크 · 국립공주대학교', '(충남) 지역에너지 문제해결 프로젝트', '에너지 절감형 제조공정 기반 라벨 · 스티커 원단 개발', '2026.09 ~ 2026.11', '완료'),
 ('광주미래차모빌리티진흥원 · 한국자동차연구원', 'e-다목적차량 주행 안정성 성능 평가 기반구축 사업', 'e-PBV 배터리팩 탑재모듈용 고점착 마이카 테이프 시제품 제작 및 신뢰성 검증', '2026.09.28 ~ 2026.11.30', '완료'),
]
def prj(org, prog, title, period, st):
    b = badge('수행 중', 'd') if st == '수행' else badge('완료')
    return f'<tr><th scope="row">{prog}<br><span style="font-size: 13px; font-weight: 400; color: {MUTED}">{org}</span></th><td>{title}</td><td style="white-space: nowrap">{period}</td><td>{b}</td></tr>'

projects = section('projects', GREY, head('APPENDIX 2 · NATIONAL R&amp;D', '정부 R&amp;D · 사업화 과제 4건') + f'''
<div style="overflow-x: auto; background: #FFFFFF; padding: 8px 24px"><table class="t"><thead><tr><th scope="col">사업 · 기관</th><th scope="col">과제 내용</th><th scope="col">기간</th><th scope="col">상태</th></tr></thead><tbody>
{''.join(prj(*p) for p in PRJ)}
</tbody></table></div>
{note('과제 상태는 2026년 12월 기준이며, 과제 종료 · 최종 평가 일정에 따라 바뀔 수 있습니다.')}''')

location = section('location', '#FFFFFF', head('LOCATION', '오시는 길') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 32px">
<div style="flex: 1 1 520px; min-width: 0; background: {GD}; color: #FFFFFF; padding: 40px; display: flex; flex-direction: column; gap: 18px">
<img src="{src('logo_w')}" alt="" style="width: 56px; height: 56px; object-fit: contain">
<p style="margin: 0; font-weight: 700; font-size: 22px; line-height: 1.5">충청남도 천안시 서북구 백석공단5길 6,<br>3층 F314호 (백석동, 백석스타비즈지식산업센터)</p>
<dl style="margin: 0; display: grid; grid-template-columns: 80px 1fr; gap: 8px 14px; font-size: 15px; color: {PALE}">
<dt style="font-family: {MONT}; font-weight: 600; color: {G}">TEL</dt><dd style="margin: 0">010-5348-2925</dd>
<dt style="font-family: {MONT}; font-weight: 600; color: {G}">E-MAIL</dt><dd style="margin: 0">kbhko@czerotech.com</dd>
</dl>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px">
<a href="https://map.naver.com/p/search/%EB%B0%B1%EC%84%9D%EC%8A%A4%ED%83%80%EB%B9%84%EC%A6%88%EC%A7%80%EC%8B%9D%EC%82%B0%EC%97%85%EC%84%BC%ED%84%B0" style="background: {G}; color: {INK}; text-decoration: none; padding: 12px 22px; border-radius: 24px; font-weight: 700; font-size: 15px">네이버 지도</a>
<a href="https://map.kakao.com/?q=%EB%B0%B1%EC%84%9D%EC%8A%A4%ED%83%80%EB%B9%84%EC%A6%88%EC%A7%80%EC%8B%9D%EC%82%B0%EC%97%85%EC%84%BC%ED%84%B0" style="border: 1.5px solid #FFFFFF; color: #FFFFFF; text-decoration: none; padding: 11px 22px; border-radius: 24px; font-weight: 700; font-size: 15px">카카오맵</a>
</div>
</div>
<img src="{src('building')}" alt="백석스타비즈지식산업센터 건물" style="flex: 1 1 420px; min-width: 0; height: 340px; object-fit: cover; display: block">
</div>''')

body = '\n\n'.join([
 tabs('회사소개 바로가기', TABS),
 subvisual('COMPANY', 'YOUR RELIABLE PARTNER FOR INNOVATION', [('회사소개', 'Company.dc.html'), ('인사말', '#greeting')], [(t, h) for h, t in TABS]),
 intro('About C-ZERO', '씨제로티는 원천소재인 고분자부터 직접 합성해<br>기능성 테이프와 필름을 만드는 부품소재기업입니다.'),
 greeting, vision, overview, history, org, location,
 cta_band('제품 샘플이나 회사소개서가 필요하신가요?', '용도와 필요한 물성을 알려주시면 담당자가 연락드립니다.', [btn('문의하기', 'Contact.dc.html'), btn('제품 보기', 'Products.dc.html', 'w')]),
])
open('/home/claude/czt/project/Company.dc.html', 'w', encoding='utf-8').write(page('씨제로티 회사소개', 'company', body, 8600))
print('company ok')


KEYEQ = [('합성 반응 장치', '시료 제조', '점착 고분자 합성 · 배합 개발'), ('분별 증류기', '시료 제조', '용제 분리 · 정제'), ('점착력 측정기', '물성 평가', '180° 박리 점착력'), ('점도 측정기', '물성 평가', '점착제 점도 관리'), ('내열도 시험기', '물성 평가', '유지력 · 내열 시험'), ('Ball Tack 시험기', '물성 평가', '초기 점착력')]
equipment = section('equipment', '#FFFFFF', head('APPENDIX 3 · KEY EQUIPMENT', '주요 연구 · 시험 장비') + table(['장비', '구분', '용도'], [list(e) for e in KEYEQ]) + note('이 밖에 시료 제조 · 물성 평가용 장비를 갖추고 있습니다 (총 13종). 품질관리실 · 연구실은 생산 · 품질 페이지에서 볼 수 있습니다.'))

# ---------- 별첨 자료 page ----------
CERT_TABS = [(('Company.dc.html' if h.startswith('#') else h), t) for h, t in TABS]
cert_tabs = tabs('회사소개 바로가기', CERT_TABS, [t for h, t in TABS].index('별첨 자료'))
cert_body = '\n\n'.join([
 cert_tabs,
 subvisual('APPENDIX', 'PATENTS · TESTS · CERTIFICATION · NATIONAL R&amp;D', [('회사소개', 'Company.dc.html'), ('별첨 자료', 'Certification.dc.html')], [('특허 · 시험 · 인증', '#ip'), ('정부과제', '#projects'), ('주요 장비', '#equipment')]),
 intro('Appendix', '특허 · 시험 · 인증 · 정부과제 · 주요 장비 자료를<br>별첨으로 모았습니다.'),
 ip, projects, equipment,
 cta_band('특허 · 시험 자료가 필요하신가요?', '시험성적서와 특허 자료는 문의 주시면 확인 후 보내드립니다.', [btn('문의하기', 'Contact.dc.html'), btn('기술 보기', 'Technology.dc.html', 'w')]),
])
open('/home/claude/czt/project/Certification.dc.html', 'w', encoding='utf-8').write(page('씨제로티 별첨 자료', 'company', cert_body, 4200))
print('cert ok')
