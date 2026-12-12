from common import *

def lockup(bg, logo, name_c, sub_c, label, border=''):
    return f'''<figure style="margin: 0; display: flex; flex-direction: column; gap: 10px; min-width: 0">
<div style="background: {bg}; {border}height: 220px; display: flex; align-items: center; justify-content: center; gap: 18px">
<img src="{src(logo)}" alt="씨제로티 공식 로고" style="width: 92px; height: 92px; object-fit: contain">
<span style="display: flex; flex-direction: column; line-height: 1.15"><span style="font-weight: 700; font-size: 34px; letter-spacing: -0.5px; color: {name_c}">씨제로티</span><span style="font-family: {MONT}; font-weight: 600; font-size: 12px; letter-spacing: 2px; color: {sub_c}">CARBON ZERO TECHNOLOGY</span></span>
</div>
<figcaption style="font-size: 14px; color: {MUTED}">{label}</figcaption>
</figure>'''

def chipc(hexv, name, use, dark_text=False):
    tc = INK if dark_text else '#FFFFFF'
    return f'<div style="display: flex; flex-direction: column; min-width: 0; border: 1px solid {LINE}"><div style="height: 110px; background: {hexv}; color: {tc}; display: flex; align-items: flex-end; padding: 14px; font-family: {MONT}; font-weight: 700">{hexv}</div><div style="padding: 14px; display: flex; flex-direction: column; gap: 4px"><b style="font-size: 15px">{name}</b><span style="font-size: 13px; color: {MUTED}">{use}</span></div></div>'

body = f'''<div style="font-family: 'Noto Sans KR', sans-serif; color: #222222; background: #FFFFFF; padding: 56px 64px; display: flex; flex-direction: column; gap: 36px">
<div style="display: flex; flex-direction: column; gap: 6px">
<p style="margin: 0; font-family: {MONT}; font-weight: 600; font-size: 14px; letter-spacing: 1px; color: {GT}">BRAND IDENTITY</p>
<h1 style="margin: 0; font-size: 32px">씨제로티 공식 로고 · 브랜드 컬러</h1>
<p style="margin: 0; font-size: 15px; color: {MUTED}">로고 원본은 2026년 11월 회사소개서에 들어 있는 파일을 썼습니다. 홈페이지 색은 로고의 그린(#62B33D)과 블랙에 맞췄습니다.</p>
</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px">
{lockup('#FFFFFF', 'logo_c', INK, GT, '기본 · 밝은 배경', f'border: 1px solid {LINE}; ')}
{lockup(INK, 'logo_w', '#FFFFFF', G, '반전 · 어두운 배경')}
{lockup(GD, 'logo_w', '#FFFFFF', '#DCEFD0', '그린 배경 · 히어로 · 서브 비주얼')}
</div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px">
{chipc(G, 'Brand Green', '로고 · 강조 버튼 · 그래프 (흰 글씨 X)', True)}
{chipc(INK, 'Carbon Black', '로고 · 본문 제목 · 다크 섹션')}
{chipc(GD, 'Deep Green', '히어로 · 서브 비주얼 배경')}
{chipc(GT, 'Text Green', '흰 배경 위 강조 글씨 · 링크')}
</div>
</div>'''

html = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>씨제로티 로고 · 브랜드 컬러</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;500;600;700&family=Noto+Sans+KR:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FFFFFF}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1200,"height":760}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('/home/claude/czt/project/Logo.dc.html', 'w', encoding='utf-8').write(html)
print('logo ok')
