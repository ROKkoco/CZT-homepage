from common import *

def info(icon_path, label, value, sub=''):
    s = f'<span style="font-size: 14px; color: {MUTED}">{sub}</span>' if sub else ''
    return f'''<div style="background: #FFFFFF; border: 1px solid {LINE}; padding: 32px 28px; display: flex; flex-direction: column; gap: 12px; min-width: 0">
<svg aria-hidden="true" viewBox="0 0 24 24" style="width: 34px; height: 34px" fill="none" stroke="{GT}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icon_path}</svg>
<span style="font-family: {MONT}; font-weight: 600; font-size: 14px; letter-spacing: 1px; color: {GT}">{label}</span>
<b style="font-size: 20px; line-height: 1.5; word-break: keep-all">{value}</b>
{s}
</div>'''

PHONE = '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"></path>'
MAIL = '<rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path>'
PIN = '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"></path><circle cx="12" cy="9.5" r="2.5"></circle>'

infos = section('info', '#FFFFFF', f'''<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
{info(PHONE, 'TEL', '010-5348-2925', '평일 09:00 ~ 18:00')}
{info(MAIL, 'E-MAIL', '<a href="mailto:kbhko@czerotech.com" style="color: #222222">kbhko@czerotech.com</a>', '자료 · 샘플 요청은 메일로 보내주셔도 됩니다')}
{info(PIN, 'ADDRESS', '충청남도 천안시 서북구 백석공단5길 6, 3층 F314호', '백석스타비즈지식산업센터')}
</div>''', pad='0 32px 96px')

def need(no, q, a, href):
    return f'''<a href="{href}" style="text-decoration: none; color: #FFFFFF; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.14); padding: 28px; display: flex; flex-direction: column; gap: 14px; min-width: 0">
<span style="font-family: {MONT}; font-weight: 700; font-size: 16px; color: {G}">{no}</span>
<p style="margin: 0; font-size: 18px; line-height: 1.6">{q}</p>
<p style="margin: auto 0 0; font-size: 15px; font-weight: 700; color: {G}">→ {a}</p>
</a>'''

needs = section('needs', DARK, head('SOLUTIONS', '이런 과제가 있다면', '', dark=True) + f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px">
{need('01', '마이카 시트가 잘 붙지 않아 배터리 열전이 대응이 어렵다', '마이카 테이프 · 고전압 케이블', 'Products.dc.html')}
{need('02', '땀 · 체온 변화에 버티고, 뗄 때 아프지 않은 테이프가 필요하다', '체온인지 반응형 스마트 스포츠테이프', 'Products.dc.html')}
{need('03', '점착 코팅 공정의 용제와 건조 에너지를 줄이고 싶다', '탄소저감 재활용 점착소재', 'Technology.dc.html')}
</div>''', color='#FFFFFF')

def field(label, el, full=False):
    col = 'grid-column: 1 / -1; ' if full else ''
    return f'<label style="{col}display: flex; flex-direction: column; gap: 8px; font-size: 15px; font-weight: 500"><span>{label}</span>{el}</label>'
INP = 'style="height: 52px; box-sizing: border-box; background: #FFFFFF; border: 1px solid #CFCFCF; padding: 0 14px"'
REQ = f'<span style="color: {GT}" aria-hidden="true"> *</span>'

form = section('form', GREY, head('INQUIRY', '문의하기', '용도, 피착재, 면재 · 이형재 조합, 필요한 물성을 알려주시면 시생산 샘플로 함께 검토합니다. 투자 · 협력 문의도 받습니다.') + f'''
<form style="background: #FFFFFF; padding: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px">
{field('회사명' + REQ, f'<input type="text" aria-required="true" {INP}>')}
{field('담당자' + REQ, f'<input type="text" aria-required="true" {INP}>')}
{field('이메일' + REQ, f'<input type="email" aria-required="true" {INP}>')}
{field('연락처', f'<input type="tel" {INP}>')}
{field('문의 유형', '<select style="height: 52px; box-sizing: border-box; background: #FFFFFF; border: 1px solid #CFCFCF; padding: 0 12px"><option>샘플 평가</option><option>제품 구매</option><option>공동 개발</option><option>투자 · 협력</option><option>기타</option></select>')}
{field('관심 제품', '<select style="height: 52px; box-sizing: border-box; background: #FFFFFF; border: 1px solid #CFCFCF; padding: 0 12px"><option>탄소저감 · 리사이클 점착소재</option><option>마이카 테이프</option><option>스마트 스포츠테이프</option><option>스마트폰 · 전자용 테이프</option><option>자동차용 테이프</option><option>기타</option></select>')}
{field('문의 내용' + REQ, '<textarea rows="7" aria-required="true" placeholder="용도, 피착재, 필요한 물성을 알려주세요" style="box-sizing: border-box; background: #FFFFFF; border: 1px solid #CFCFCF; padding: 14px; resize: vertical"></textarea>', True)}
<div style="grid-column: 1 / -1; background: {GREY}; padding: 20px 22px; display: flex; flex-direction: column; gap: 12px; font-size: 14px; line-height: 1.7; color: {BODY}">
<b style="font-size: 15px; color: #222222">개인정보 수집 · 이용 안내</b>
<span>수집 항목: 회사명, 담당자 성명, 이메일, 연락처, 문의 내용 · 목적: 문의 응대 및 상담 · 보유 기간: 문의 처리 완료 후 1년</span>
<span>동의하지 않을 수 있으며, 동의하지 않으면 문의를 접수할 수 없습니다. 자세한 내용은 <a href="Privacy.dc.html" style="color: {GT}; font-weight: 700">개인정보처리방침</a>을 확인해 주세요.</span>
<label style="display: flex; align-items: center; gap: 10px; font-weight: 700; color: #222222; cursor: pointer"><input type="checkbox" aria-required="true" style="width: 20px; height: 20px; accent-color: {GT}">개인정보 수집 · 이용에 동의합니다</label>
</div>
<button type="button" style="grid-column: 1 / -1; justify-self: center; height: 56px; padding: 0 56px; background: {G}; color: {INK}; border: none; border-radius: 28px; font-weight: 700; font-size: 17px; cursor: pointer">문의 보내기</button>
</form>''')

location = section('location', '#FFFFFF', head('LOCATION', '오시는 길') + f'''
<div style="display: flex; flex-wrap: wrap; gap: 32px">
<div style="flex: 1 1 520px; min-width: 0; background: {GD}; color: #FFFFFF; padding: 40px; display: flex; flex-direction: column; gap: 18px">
<img src="{src('logo_w')}" alt="" style="width: 56px; height: 56px; object-fit: contain">
<p style="margin: 0; font-weight: 700; font-size: 22px; line-height: 1.5">충청남도 천안시 서북구 백석공단5길 6,<br>3층 F314호 (백석동, 백석스타비즈지식산업센터)</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px">
<a href="https://map.naver.com/p/search/%EB%B0%B1%EC%84%9D%EC%8A%A4%ED%83%80%EB%B9%84%EC%A6%88%EC%A7%80%EC%8B%9D%EC%82%B0%EC%97%85%EC%84%BC%ED%84%B0" style="background: {G}; color: {INK}; text-decoration: none; padding: 12px 22px; border-radius: 24px; font-weight: 700; font-size: 15px">네이버 지도</a>
<a href="https://map.kakao.com/?q=%EB%B0%B1%EC%84%9D%EC%8A%A4%ED%83%80%EB%B9%84%EC%A6%88%EC%A7%80%EC%8B%9D%EC%82%B0%EC%97%85%EC%84%BC%ED%84%B0" style="border: 1.5px solid #FFFFFF; color: #FFFFFF; text-decoration: none; padding: 11px 22px; border-radius: 24px; font-weight: 700; font-size: 15px">카카오맵</a>
</div>
</div>
<img src="{src('building')}" alt="백석스타비즈지식산업센터 건물" style="flex: 1 1 420px; min-width: 0; height: 320px; object-fit: cover; display: block">
</div>''')

body = '\n\n'.join([
 subvisual('CONTACT US', 'LET&#39;S SOLVE IT TOGETHER', [('고객문의', 'Contact.dc.html'), ('문의하기', '#form')], [('연락처', '#info'), ('이런 과제가 있다면', '#needs'), ('문의하기', '#form'), ('오시는 길', '#location')]),
 intro('Contact', '붙이기 어려운 곳,<br>씨제로티와 함께 풀겠습니다.'),
 infos, needs, form, location,
])
open('/home/claude/czt/project/Contact.dc.html', 'w', encoding='utf-8').write(page('씨제로티 고객문의', 'contact', body, 3900))
print('contact ok')

# ---------- policy pages ----------
def policy_switch(active):
    a = [('Privacy.dc.html', '개인정보처리방침'), ('NoEmail.dc.html', '이메일무단수집거부')]
    out = []
    for i, (h, t) in enumerate(a):
        if i == active:
            out.append(f'<a href="{h}" style="background: {GT}; color: #FFFFFF; text-decoration: none; padding: 18px 12px; text-align: center">{t}</a>')
        else:
            out.append(f'<a href="{h}" style="color: #555555; text-decoration: none; padding: 18px 12px; text-align: center">{t}</a>')
    return f'''<nav aria-label="정책 바로가기" style="background: #F4F4F4; border-bottom: 1px solid {LINE}">
<div style="max-width: 760px; margin: 0 auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); font-size: 16px; font-weight: 500">{''.join(out)}</div>
</nav>'''

def art(no, title, inner):
    return f'''<article style="display: flex; flex-direction: column; gap: 12px; padding: 28px 0; border-bottom: 1px solid {LINE}">
<h2 style="margin: 0; font-size: 20px; line-height: 1.5">제{no}조 {title}</h2>
<div style="display: flex; flex-direction: column; gap: 8px; font-size: 16px; line-height: 1.8; color: {BODY}">{inner}</div>
</article>'''
P = lambda t: f'<p style="margin: 0">{t}</p>'
UL = lambda items: '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

privacy_body = section('', '#FFFFFF', f'''{P('㈜씨제로티(이하 "회사")는 「개인정보 보호법」에 따라 정보주체의 개인정보를 보호하고 관련 고충을 신속하게 처리하기 위해 다음과 같이 개인정보처리방침을 정합니다.')}
<div style="display: flex; flex-direction: column; border-top: 2px solid {INK}">
{art(1, '처리하는 개인정보 항목', UL(['필수: 회사명, 담당자 성명, 이메일, 문의 내용', '선택: 연락처', '홈페이지 이용 과정에서 접속 기록 등이 자동으로 생성될 수 있습니다.']))}
{art(2, '개인정보의 처리 목적', P('고객 문의 응대, 샘플 · 견적 · 기술 상담, 투자 · 협력 상담에 필요한 연락에만 이용하며, 다른 목적으로 이용하지 않습니다.'))}
{art(3, '처리 및 보유 기간', P('문의 처리 완료 후 1년간 보유한 뒤 지체 없이 파기합니다. 다만 관계 법령에 따라 보존할 필요가 있으면 그 기간 동안 보관합니다.'))}
{art(4, '개인정보의 제3자 제공', P('회사는 정보주체의 동의가 있거나 법률에 특별한 규정이 있는 경우를 제외하고 개인정보를 제3자에게 제공하지 않습니다.'))}
{art(5, '개인정보 처리의 위탁', P('회사는 현재 개인정보 처리 업무를 외부에 위탁하지 않습니다. 위탁하게 되면 그 내용을 이 방침에 공개합니다.'))}
{art(6, '개인정보의 파기', P('보유 기간이 지나거나 처리 목적을 이룬 개인정보는 지체 없이 파기합니다. 전자 파일은 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.'))}
{art(7, '정보주체의 권리와 행사 방법', P('정보주체는 언제든지 개인정보의 열람, 정정 · 삭제, 처리 정지를 요구할 수 있습니다. 아래 개인정보 보호 담당 부서에 이메일 또는 전화로 요청하면 지체 없이 조치합니다.'))}
{art(8, '개인정보의 안전성 확보 조치', P('개인정보에 접근할 수 있는 담당자를 최소한으로 정하고, 접근 권한 관리와 비밀번호 설정 등 안전한 관리에 필요한 조치를 하고 있습니다.'))}
{art(9, '개인정보 보호 담당 부서', UL(['담당 부서: 경영팀', '전화: 010-5348-2925', '이메일: kbhko@czerotech.com']))}
{art(10, '권익침해 구제 방법', P('개인정보 침해에 대한 신고나 상담이 필요하면 아래 기관에 문의할 수 있습니다.') + UL(['개인정보침해신고센터 (privacy.kisa.or.kr / 국번 없이 118)', '개인정보분쟁조정위원회 (www.kopico.go.kr / 1833-6972)', '대검찰청 (www.spo.go.kr / 국번 없이 1301)', '경찰청 (ecrm.police.go.kr / 국번 없이 182)']))}
{art(11, '개인정보처리방침의 변경', P('이 개인정보처리방침은 [시행일 입력]부터 적용됩니다. 내용이 바뀌면 홈페이지를 통해 알립니다.'))}
</div>''', pad='72px 32px 112px', maxw=960, gap=24)

open('/home/claude/czt/project/Privacy.dc.html', 'w', encoding='utf-8').write(page('씨제로티 개인정보처리방침', 'none', '\n\n'.join([
 subvisual('PRIVACY POLICY', 'PERSONAL INFORMATION PROCESSING POLICY', [('고객문의', 'Contact.dc.html'), ('개인정보처리방침', 'Privacy.dc.html')], [('개인정보처리방침', 'Privacy.dc.html'), ('이메일무단수집거부', 'NoEmail.dc.html')]),
 policy_switch(0), privacy_body]), 3200))
print('privacy ok')

noemail_body = section('', '#FFFFFF', f'''<div style="border: 1px solid {LINE}; border-top: 2px solid {INK}; padding: 48px 40px; display: flex; flex-direction: column; align-items: center; gap: 24px; text-align: center">
<svg aria-hidden="true" viewBox="0 0 24 24" style="width: 56px; height: 56px" fill="none" stroke="{GT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path><path d="M4 20L20 4"></path></svg>
<h2 style="margin: 0; font-size: 26px">이메일 무단 수집 거부</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.9; color: {BODY}; max-width: 720px">본 웹사이트에 게시된 이메일 주소가 전자우편 수집 프로그램이나 그 밖의 기술적 장치를 이용하여 무단으로 수집되는 것을 거부합니다. 이를 위반하면 「정보통신망 이용촉진 및 정보보호 등에 관한 법률」에 따라 처벌받을 수 있습니다.</p>
</div>''', pad='72px 32px 112px', maxw=960)

open('/home/claude/czt/project/NoEmail.dc.html', 'w', encoding='utf-8').write(page('씨제로티 이메일무단수집거부', 'none', '\n\n'.join([
 subvisual('NO EMAIL COLLECTION', 'WE REFUSE UNAUTHORIZED EMAIL HARVESTING', [('고객문의', 'Contact.dc.html'), ('이메일무단수집거부', 'NoEmail.dc.html')], [('개인정보처리방침', 'Privacy.dc.html'), ('이메일무단수집거부', 'NoEmail.dc.html')]),
 policy_switch(1), noemail_body]), 1500))
print('noemail ok')
