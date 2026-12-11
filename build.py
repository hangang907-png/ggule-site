#!/usr/bin/env python3
"""꿀 스튜디오 사이트 생성기: src/ 의 이미지 + 아래 내용 → docs/ (GitHub Pages가 docs/ 를 서빙).
사용: python3 build.py   (바꿀 값은 SITE 딕셔너리만)"""
import pathlib, shutil, html

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs"

SITE = {
    "domain": "ggule.shop",
    "email": "contact@ggule.shop",
    "name_ko": "꿀 스튜디오",
    "name_en": "STUDIO GGULE",
    "rep": "이규한",
    "rep_en": "Gyuhan Lee",
    "biz_no": "270-24-02767",
    "mail_order_no": "",  # 통신판매업 신고번호는 영업 연락 때문에 사이트에 안 싣는다(10-21 사장님 결정, 주소도)
    "privacy_effective": "2026년 12월 18일",
    "privacy_effective_en": "December 18, 2026",
}

CSS = """
:root{--bg:#fffaf0;--fg:#2a2118;--muted:#6f6253;--card:#fff;--line:#eadfcb;--accent:#e8a317;--accent-ink:#8a5a00}
@media (prefers-color-scheme:dark){:root{--bg:#17130e;--fg:#f3ead9;--muted:#b4a68f;--card:#211b14;--line:#3a2f22;--accent:#f2b230;--accent-ink:#f6c55a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.7 system-ui,-apple-system,"Segoe UI","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif;word-break:keep-all}
a{color:var(--accent-ink)}a:hover{text-decoration-thickness:2px}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
header.top{border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--fg);text-decoration:none}
.logo svg{width:30px;height:30px;flex:none}.logo span{white-space:nowrap}nav{white-space:nowrap}
nav a{margin-left:16px;color:var(--muted);text-decoration:none;font-size:15px}nav a:hover{color:var(--fg)}
.hero{padding:72px 0 40px}
.hero h1{font-size:clamp(30px,6vw,46px);line-height:1.25;margin:0 0 14px;letter-spacing:-.02em}
.hero p{color:var(--muted);font-size:18px;margin:0;max-width:640px}
h2{font-size:24px;margin:48px 0 18px;letter-spacing:-.01em}
.games{display:grid;gap:24px}
.game{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:grid;grid-template-columns:1fr 1fr}
.game img{width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:920/430}
.game .body{padding:22px 24px}
.game h3{margin:0 0 4px;font-size:21px}
.tag{display:inline-block;font-size:12.5px;font-weight:700;color:var(--accent-ink);border:1px solid var(--accent);border-radius:99px;padding:1px 10px;margin:0 6px 10px 0}
.game p{margin:0 0 8px}.game .meta{color:var(--muted);font-size:14.5px}
@media (max-width:720px){.game{grid-template-columns:1fr}.game img{aspect-ratio:auto}nav a{margin-left:10px;font-size:14px}.logo{font-size:17px}}
@media (max-width:380px){nav a:first-child{display:none}}
.contact{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 24px}
footer{margin-top:64px;border-top:1px solid var(--line);padding:28px 0 40px;color:var(--muted);font-size:13.5px;line-height:1.9}
footer b{color:var(--fg);font-weight:700}
.doc h1{font-size:30px;margin:48px 0 6px}.doc .lead{color:var(--muted);margin:0 0 28px}
.doc h2{font-size:19px;margin:34px 0 8px}.doc table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0}
.doc th,.doc td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}.doc th{background:var(--card)}
.doc .tbl{overflow-x:auto}
"""

LOGO = """<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5 27.7 9.25v13.5L16 29.5 4.3 22.75V9.25z" fill="#e8a317"/><path d="M11 12.5h10M11 16.5h10M13 20.5h6" stroke="#5a3a00" stroke-width="2.2" stroke-linecap="round"/></svg>"""


def page(lang, title, desc, body, path_depth):
    up = "../" * path_depth
    s = SITE
    if lang == "ko":
        nav = f'<a href="{up}#games">게임</a><a href="{up}privacy/">개인정보처리방침</a><a href="{up}en/" lang="en">English</a>'
        home = up or "./"
        mo = f" · 통신판매업 신고 {s['mail_order_no']}" if s["mail_order_no"] else ""
        foot = (f"<b>{s['name_ko']}</b> ({s['name_en']}) · 대표 {s['rep']} · 사업자등록번호 {s['biz_no']}{mo}<br>"
                f"<a href=\"mailto:{s['email']}\">{s['email']}</a><br>"
                f"<a href=\"{up}privacy/\"><b>개인정보처리방침</b></a> · © 2026 {s['name_ko']}")
        brand = s["name_ko"]
    else:
        nav = f'<a href="{up}en/#games">Games</a><a href="{up}en/privacy/">Privacy</a><a href="{up}" lang="ko">한국어</a>'
        home = f"{up}en/"
        mo = f" · Mail-order Business Reg. No. {s['mail_order_no'][1:-1]}" if s["mail_order_no"] else ""
        foot = (f"<b>{s['name_en']}</b> (꿀 스튜디오) · Representative {s['rep_en']} · Business Reg. No. {s['biz_no']}{mo}<br>"
                f"<a href=\"mailto:{s['email']}\">{s['email']}</a><br>"
                f"<a href=\"{up}en/privacy/\"><b>Privacy Policy</b></a> · © 2026 {s['name_en']}")
        brand = s["name_en"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://{s['domain']}/img/ramen.webp">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="logo" href="{home}">{LOGO}<span>{brand}</span></a><nav>{nav}</nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">{foot}</div></footer>
</body>
</html>
"""


def game(img, alt, title, tags, text, meta):
    t = "".join(f'<span class="tag">{x}</span>' for x in tags)
    return (f'<article class="game"><img src="{img}" alt="{html.escape(alt)}" width="920" height="430" loading="lazy">'
            f'<div class="body"><h3>{title}</h3>{t}<p>{text}</p><p class="meta">{meta}</p></div></article>')


# ---------- 한국어 홈 (세컨즈 아웃은 스팀 국내 판매 제외라 STOVE만 적는다) ----------
HOME_KO = f"""
<section class="hero"><h1>작고 단단한 게임을 만듭니다.</h1>
<p>{SITE['name_ko']}는 1인 게임 개발 스튜디오입니다. 손에 금방 붙고, 한 판이 짧고, 다시 하고 싶어지는 게임을 만듭니다.</p></section>
<h2 id="games">게임</h2>
<div class="games">
{game("img/seconds-out.webp", "세컨즈 아웃 대표 그림", "세컨즈 아웃", ["PC", "모바일"],
      "마우스가 주먹이 되는 권투 게임. 손짓으로 잽·훅·어퍼를 뻗고, 코너에서 들려오는 세컨의 목소리를 따라 세컨드 윈드를 터뜨린다. 커리어는 단 한 번.",
      "원스토어 판매 중 · STOVE 출시 준비 중")}
{game("img/ramen.webp", "라면 식는다 대표 그림", "라면 식는다", ["모바일", "판매 중"],
      "괴수 영화의 주인공이 됐다. 그런데 아주 작다. 컵라면이 불기 전에 촬영을 끝내야 하는 괴수 특촬 복싱 액션.",
      "원스토어 판매 중 · 1~3막 무료 체험")}
</div>
<h2 id="contact">연락</h2>
<div class="contact">게임 문의, 버그 제보, 제휴 제안은 <a href="mailto:{SITE['email']}">{SITE['email']}</a> 로 보내 주세요.</div>
"""

HOME_EN = f"""
<section class="hero"><h1>Small games, built to hit hard.</h1>
<p>{SITE['name_en']} is a one-person game studio in Korea. We make games that are quick to learn, short to play and hard to put down.</p></section>
<h2 id="games">Games</h2>
<div class="games">
{game("../img/seconds-out.webp", "Seconds Out key art", "Seconds Out", ["PC", "Mobile"],
      "Box with your mouse and fight with your feet. A boxing roguelike career where every round is read, timed and earned.",
      "ONE store (Korea) · Steam coming soon")}
{game("../img/ramen.webp", "Ramen's Getting Cold key art", "Ramen's Getting Cold", ["Mobile", "Out now"],
      "Kaiju-movie boxing. One take = one cup of instant ramen. You are the monster — a very small one.",
      "Out now on ONE store (Korea) · free first three acts")}
</div>
<h2 id="contact">Contact</h2>
<div class="contact">For support, bug reports or business inquiries, email <a href="mailto:{SITE['email']}">{SITE['email']}</a>.</div>
"""

PRIV_KO = f"""
<article class="doc">
<h1>개인정보처리방침</h1>
<p class="lead">{SITE['name_ko']}(이하 "스튜디오")는 「개인정보 보호법」 제30조에 따라 이용자의 개인정보를 보호하고 관련 고충을 신속하게 처리하기 위해 다음과 같이 개인정보처리방침을 공개합니다. 시행일: {SITE['privacy_effective']}</p>
<p>변경 안내(2026년 12월 11일 알림, 12월 18일 시행): Seconds Out 경기 기록 보내기(5항)로 받는 항목에 상황 경기의 목표와 달성 여부, 광고를 보고 시작한 경기인지, 내려받은 스토어를 더하고, 안드로이드 배포 스토어에 원스토어를 적었습니다. 이전 방침은 2026년 12월 9일 시행본입니다.</p>

<h2>1. 요약</h2>
<p>스튜디오는 게임 안에서 회원가입·로그인을 받지 않으며 이름, 연락처 같은 개인정보를 직접 수집하지 않습니다. 게임 설정과 진행 기록은 이용자의 기기(웹 게임은 브라우저 저장소)에만 저장되고 스튜디오로 전송되지 않습니다. 예외는 아래 세 가지입니다.</p>
<ul><li>광고가 들어간 모바일 게임·앱(Seconds Out 모바일, 쉬운 맞고, 꿀사이즈): 광고 제공을 Google에 맡기며, Google이 광고 ID 등을 처리합니다(4항).</li>
<li>이용자가 이메일로 문의한 경우: 답변에 필요한 범위에서 이메일 주소와 문의 내용을 처리합니다(3항).</li>
<li>Seconds Out에서 [경기 기록 보내기]를 켠 경우: 경기마다 조작 습관 숫자를 이름 없이 받습니다(5항). 처음에는 꺼져 있습니다.</li></ul>

<h2>2. 게임·앱별 처리 현황</h2>
<div class="tbl"><table>
<tr><th>게임·앱</th><th>스튜디오가 받는 정보</th><th>기기에 저장되는 정보</th><th>외부 서비스</th></tr>
<tr><td>라면 식는다 (Android)</td><td>없음</td><td>설정, 기록, 구매 여부(본편)</td><td>배포 스토어(원스토어, Google Play)의 인앱 결제</td></tr>
<tr><td>한 칼 (Android)</td><td>없음</td><td>설정, 기록, 마지막 판 다시 보기, 구매 여부(본편)</td><td>배포 스토어(원스토어)의 인앱 결제</td></tr>
<tr><td>Seconds Out (PC)</td><td>[경기 기록 보내기]를 켠 경우에만 경기 조작 습관 숫자(5항)</td><td>설정, 커리어 진행, 기록</td><td>Steam (클라우드 저장·도전 과제를 쓰는 경우 Valve가 처리), Cloudflare (경기 기록 보관, 켠 경우)</td></tr>
<tr><td>Seconds Out (Android)</td><td>[경기 기록 보내기]를 켠 경우에만 경기 조작 습관 숫자(5항)</td><td>설정, 커리어 진행, 기록</td><td>Google AdMob (보상형 광고), 배포 스토어(Google Play·원스토어), Cloudflare (경기 기록 보관, 켠 경우)</td></tr>
<tr><td>쉬운 맞고 (Android)</td><td>없음</td><td>설정, 프로필(레벨·기록), 구매 여부(광고 제거)</td><td>Google AdMob (광고), 배포 스토어(Google Play, 원스토어)</td></tr>
<tr><td>꿀사이즈 HoneySize (Android·iOS)</td><td>없음</td><td>설정, 최근 작업 목록(결과 파일 위치·적용한 옵션), 저장한 제출 조건, 누적 사용 횟수</td><td>Google AdMob (광고), 배포 스토어(Google Play, App Store, 원스토어)</td></tr>
</table></div>
<p>꿀사이즈는 이용자가 고른 사진·파일을 기기 안에서만 변환하며, 사진과 그 안의 위치정보(EXIF)를 스튜디오나 다른 서버로 보내지 않습니다. 사진은 이용자가 직접 고른 것만 읽습니다.</p>
<p>게임을 지우거나 브라우저 데이터를 지우면 기기에 저장된 정보도 함께 지워집니다. 스토어에서 구매·결제할 때의 정보는 각 스토어(Valve, itch.io, Google, 원스토어)가 자신의 방침에 따라 처리하며 스튜디오는 이용자의 결제 정보를 받지 않습니다.</p>
<p>라면 식는다는 어린이도 즐기는 게임입니다. 이용자에게서 개인정보나 기기 식별자를 받지 않고, 광고·외부 링크·채팅이 없으며, 본편 구매 전에 어른 확인을 거칩니다.</p>

<h2>3. 문의 처리</h2>
<div class="tbl"><table>
<tr><th>목적</th><th>항목</th><th>보유 기간</th></tr>
<tr><td>문의·버그 제보 답변, 환불 등 소비자 분쟁 처리</td><td>이메일 주소, 이름(적은 경우), 문의 내용과 첨부 파일</td><td>답변 완료 후 1년 뒤 파기. 단 「전자상거래 등에서의 소비자보호에 관한 법률」에 따른 소비자 불만·분쟁 처리 기록은 3년</td></tr>
</table></div>

<h2>4. 광고 (Seconds Out 모바일, 쉬운 맞고, 꿀사이즈)</h2>
<p>Seconds Out 모바일판은 이용자가 단추를 눌러 고른 경우에만 보상형 광고를, 쉬운 맞고는 무료 게임 운영을 위해 판이 끝난 뒤 전면 광고를, 꿀사이즈는 작업 결과 화면 아래 배너와 결과 화면을 나갈 때 전면 광고를 보여 주며, 광고 게재를 아래와 같이 위탁합니다.</p>
<div class="tbl"><table>
<tr><th>수탁자</th><th>위탁 업무</th><th>처리 항목</th><th>보유 기간</th></tr>
<tr><td>Google LLC (AdMob) · 미국</td><td>광고 게재·측정·분석, 부정 클릭 방지</td><td>광고 ID·앱 세트 ID, 기기·앱 정보와 진단 정보, IP 주소와 IP로 짐작한 대략적 위치, 앱 실행·탭·광고 노출·클릭 정보</td><td>Google 개인정보처리방침에 따름</td></tr>
</table></div>
<p>처음 실행할 때 광고 개인정보 동의 창이 나오며(Seconds Out은 법에 따라 동의가 필요한 지역에서만), 맞춤형 광고 동의는 게임·앱 설정의 [광고 개인정보 설정](Seconds Out은 [광고 개인정보 선택])에서 언제든 바꿀 수 있습니다. 안드로이드는 기기 설정(설정 → 개인정보 보호 → 광고)에서 광고 ID를 재설정하거나 삭제할 수 있습니다. iOS(꿀사이즈)는 처음 실행할 때 앱 추적 허용 여부를 묻고(App Tracking Transparency), 허용한 경우에만 광고 식별자(IDFA)가 Google에 전달됩니다. 허용하지 않아도 앱은 똑같이 쓸 수 있으며, 설정 → 개인정보 보호 및 보안 → 추적에서 언제든 바꿀 수 있습니다. 이 정보는 정보통신망을 통해 앱 실행 중 Google 서버로 전송됩니다. 자세한 내용: <a href="https://policies.google.com/privacy?hl=ko">Google 개인정보처리방침</a>, <a href="https://policies.google.com/technologies/partner-sites?hl=ko">Google이 파트너 앱의 정보를 사용하는 방법</a>.</p>

<h2>5. 경기 기록 보내기 (Seconds Out)</h2>
<p>AI 상대를 사람처럼 싸우게 다듬고 난이도를 맞추려고, 이용자가 동의한 경우에만 경기가 끝날 때 아래 정보를 받습니다. 처음 경기를 마친 뒤 한 번 묻고, 게임 설정의 [경기 기록 보내기]에서 언제든 켜고 끌 수 있습니다.</p>
<div class="tbl"><table>
<tr><th>목적</th><th>항목</th><th>보유 기간</th></tr>
<tr><td>AI 상대의 움직임·난이도 조정, 게임 균형 분석</td><td>설치할 때 게임이 만든 임의 번호, 경기 숫자(펀치 수·종류, 맞힌 수와 맞은 수, 가드·거리·머리 움직임, 연타 묶음과 피하기 반응, 경기 시간·승패), 경기 종류·끝난 방식·라운드, 상황 경기의 목표와 달성 여부, 광고를 보고 시작한 경기인지, 게임 버전, 내려받은 스토어, 운영체제 이름, 게임 언어, 조작 방식</td><td>받은 날부터 2년 뒤 파기. 설정에서 끄면 그 번호로 받은 기록을 바로 삭제</td></tr>
</table></div>
<p>이름, 계정, Steam ID, 기기 식별자, 광고 ID, 위치는 받지 않습니다. 전송 과정에서 Cloudflare가 IP 주소를 처리하지만(요청 과다 차단), 스튜디오의 서버는 IP 주소를 저장하지 않습니다. 게임을 지우면 그 번호를 알 수 없게 되어 따로 지울 수 없으므로, 그 기록은 보유 기간이 끝날 때 파기합니다. 기록 보관은 아래와 같이 위탁하며 국외(미국)로 이전됩니다.</p>
<div class="tbl"><table>
<tr><th>수탁자 · 국가</th><th>위탁 업무</th><th>이전 시기·방법</th><th>보유 기간</th></tr>
<tr><td>Cloudflare, Inc. · 미국 (연락처 privacyquestions@cloudflare.com)</td><td>경기 기록 수신·저장 서버 운영</td><td>경기가 끝날 때 정보통신망으로 전송</td><td>위 보유 기간과 같음</td></tr>
</table></div>
<p>이전을 원하지 않으면 [경기 기록 보내기]를 끄면 됩니다. 꺼도 게임의 모든 기능은 그대로 씁니다.</p>

<h2>6. 제3자 제공</h2>
<p>스튜디오는 이용자의 개인정보를 제3자에게 제공하지 않습니다. 법령에 따라 수사기관 등이 요구하는 경우는 예외입니다.</p>

<h2>7. 파기</h2>
<p>보유 기간이 끝나거나 처리 목적을 이루면 지체 없이 파기합니다. 전자 파일은 복구할 수 없는 방법으로 지우고, 종이 문서는 분쇄합니다.</p>

<h2>8. 이용자의 권리</h2>
<p>이용자는 언제든 자신의 개인정보 열람, 정정, 삭제, 처리 정지를 요구할 수 있습니다. 아래 연락처로 요청하면 지체 없이 조치합니다. 만 14세 미만 아동의 법정대리인도 같은 권리를 행사할 수 있습니다.</p>

<h2>9. 안전성 확보 조치</h2>
<p>문의 메일은 2단계 인증을 켠 계정에서만 열람하고, 열람할 수 있는 사람을 대표자로 한정합니다. 경기 기록 서버는 내려받기에 별도 열쇠가 필요하고 전송은 암호화(HTTPS)합니다.</p>

<h2>10. 개인정보 보호책임자</h2>
<p>성명: {SITE['rep']} (대표) · 이메일: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
<p>개인정보 침해 신고·상담: 개인정보침해신고센터(privacy.kisa.or.kr, 국번 없이 118), 개인정보분쟁조정위원회(www.kopico.go.kr, 1833-6972), 대검찰청(www.spo.go.kr, 1301), 경찰청(ecrm.police.go.kr, 182).</p>

<h2>11. 변경</h2>
<p>이 방침을 바꾸면 시행 7일 전에 이 페이지에 알립니다. 시행일: {SITE['privacy_effective']}</p>
</article>
"""

PRIV_EN = f"""
<article class="doc">
<h1>Privacy Policy</h1>
<p class="lead">This policy explains how {SITE['name_en']} ("we") handles personal information in our games and on this website. Effective {SITE['privacy_effective_en']}.</p>
<p>Change notice (posted December 11, 2026, effective December 18, 2026): Share fight records in Seconds Out (section 5) now also covers a situation fight's goal and whether it was met, whether an ad opened the fight, and the store the game came from; ONE store is listed as a store for the Android version. The previous policy took effect on December 9, 2026.</p>

<h2>1. Summary</h2>
<p>Our games have no accounts or logins, and we do not collect your name, contact details or other personal information. Settings and progress are stored only on your device (or in your browser for web games) and are never sent to us. There are three exceptions:</p>
<ul><li>Our ad-supported mobile games and app (Seconds Out mobile, Easy Matgo, HoneySize) use Google AdMob, which processes your advertising ID and related data (section 4).</li>
<li>If you email us, we use your email address and message to reply (section 3).</li>
<li>If you turn on Share fight records in Seconds Out, we receive your habit numbers from each fight without your name (section 5). It is off until you say yes.</li></ul>

<h2>2. Per game and app</h2>
<div class="tbl"><table>
<tr><th>Game / app</th><th>Data we receive</th><th>Stored on your device</th><th>Third-party services</th></tr>
<tr><td>Seconds Out (PC)</td><td>Fight habit numbers, only if Share fight records is on (section 5)</td><td>Settings, career progress, records</td><td>Steam (Valve processes cloud saves and achievements if used), Cloudflare (stores fight records, if turned on)</td></tr>
<tr><td>Ramen's Getting Cold (Android)</td><td>None</td><td>Settings, records, purchase status (full game)</td><td>In-app purchase by the store (ONE store, Google Play)</td></tr>
<tr><td>Han Kal (Android)</td><td>None</td><td>Settings, records, last-round replay, purchase status (full game)</td><td>In-app purchase by the store (ONE store)</td></tr>
<tr><td>Seconds Out (Android)</td><td>Fight habit numbers, only if Share fight records is on (section 5)</td><td>Settings, career progress, records</td><td>Google AdMob (rewarded ads), Google Play, ONE store, Cloudflare (stores fight records, if turned on)</td></tr>
<tr><td>Easy Matgo (Android)</td><td>None</td><td>Settings, profile (level, records), purchase status (ad removal)</td><td>Google AdMob (ads), Google Play, ONE store</td></tr>
<tr><td>HoneySize (Android, iOS)</td><td>None</td><td>Settings, recent jobs (result file location, options used), saved submission presets, usage count</td><td>Google AdMob (ads), Google Play, App Store, ONE store</td></tr>
</table></div>
<p>HoneySize converts the photos and files you pick entirely on your device. Your photos and their location data (EXIF) are never sent to us or any other server. It only reads the photos you choose.</p>
<p>Uninstalling a game or clearing browser data deletes this local data. Purchases are handled by each store (Valve, itch.io, Google, ONE store) under their own policies; we never receive your payment details.</p>
<p>Ramen's Getting Cold is made to be enjoyed by children too. It collects no personal data or device identifiers from players, has no ads, external links or chat, and asks for a grown-up check before the full-game purchase.</p>

<h2>3. Support emails</h2>
<p>When you contact us we process your email address, name (if given), message and attachments to answer you and to handle refunds or disputes. We delete them one year after the conversation ends, except records of consumer complaints and disputes, which Korean law requires us to keep for three years.</p>

<h2>4. Advertising (Seconds Out mobile, Easy Matgo, HoneySize)</h2>
<p>Seconds Out on mobile shows a rewarded ad only when you choose to watch one by tapping its button, Easy Matgo shows full-screen ads between rounds and HoneySize shows a banner on the result screen and a full-screen ad when you leave a task's result screen; ads are served by Google LLC (AdMob, USA). Google processes your advertising ID and app set ID, device and app information including diagnostics, your IP address and the approximate location inferred from it, and app launch, tap and ad interaction data to serve, measure and analyze ads and prevent fraud, and retains it under its own policy. A consent form appears on first launch (in Seconds Out, only where the law requires consent); you can change your choice at any time under Settings → Ad privacy settings in the game or app (Ad privacy choices in Seconds Out), and on Android you can reset or delete your advertising ID in your device settings. On iOS, HoneySize asks on first launch whether it may track (App Tracking Transparency); your advertising identifier (IDFA) is passed to Google only if you allow it. The app works the same either way, and you can change this at any time under Settings → Privacy &amp; Security → Tracking. See <a href="https://policies.google.com/privacy">Google's Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from partner apps</a>.</p>

<h2>5. Share fight records (Seconds Out)</h2>
<p>To make the AI opponents fight more like people and to tune difficulty, we receive the following when a fight ends — only if you agree. The game asks once after your first fight, and you can turn it on or off at any time under Settings → Share fight records.</p>
<ul><li>What: a random number the game made at install, the fight's numbers (punches thrown and their kinds, landed and taken, guard, distance and head movement, combinations and defensive reactions, fight length and result), the kind of fight, how and in which round it ended, a situation fight's goal and whether it was met, whether an ad opened the fight, game version, the store the game came from, operating system name, game language and control type.</li>
<li>Not collected: your name, account, Steam ID, device identifiers, advertising ID or location. Cloudflare processes your IP address in transit (to block abuse), but our server does not store it. If you uninstall the game, the number is lost and the records can no longer be singled out, so they are deleted when the retention period ends.</li>
<li>Where: stored on Cloudflare, Inc. servers (USA), which we use to receive and store the records.</li>
<li>How long: deleted two years after we receive it. Turning the setting off deletes everything sent under that number right away.</li></ul>

<h2>6. Sharing</h2>
<p>We do not sell or share your personal information with anyone else, except when required by law.</p>

<h2>7. Your rights</h2>
<p>You can ask us to access, correct, delete or stop processing your personal information at any time. Parents or guardians of children under 14 may make the same requests.</p>

<h2>8. Contact</h2>
<p>Privacy officer: {SITE['rep_en']} (Representative) · <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>

<h2>9. Changes</h2>
<p>We will post any changes on this page at least 7 days before they take effect. Effective {SITE['privacy_effective_en']}.</p>
</article>
"""

FAVICON = LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')

NOT_FOUND = """<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>페이지를 찾을 수 없습니다</title><style>body{font:16px/1.7 system-ui,sans-serif;margin:0;display:grid;place-items:center;min-height:100vh;background:#fffaf0;color:#2a2118}@media (prefers-color-scheme:dark){body{background:#17130e;color:#f3ead9}}a{color:#e8a317}</style>
<p>페이지를 찾을 수 없습니다. <a href="/">처음으로</a> · Page not found. <a href="/en/">Home</a></p></html>"""


SUPPORT_KO = f"""<div class="wrap doc">
<h1>고객 지원</h1>
<p class="lead">{SITE['name_ko']}의 게임·앱 이용 문의, 버그 신고, 환불·구매 문의는 아래 메일로 보내 주세요. 영업일 기준 2일 안에 답장드립니다.</p>
<div class="contact">메일: <a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
<h2>꿀사이즈 (HoneySize)</h2>
<ul>
<li>사진은 기기 안에서만 변환되고 서버로 보내지 않습니다. 인터넷은 광고에만 씁니다.</li>
<li>저장한 사진은 사진 보관함(안드로이드는 갤러리 › HoneySize 앨범)에서 찾을 수 있고, 앱의 [최근 작업]에서도 다시 열 수 있습니다.</li>
<li>광고 개인정보 설정은 앱의 [설정 → 광고 개인정보 설정]에서, iOS 추적 허용은 기기의 설정 → 개인정보 보호 및 보안 → 추적에서 바꿀 수 있습니다.</li>
<li>문의할 때 기기 이름, 운영체제 버전, 앱을 받은 스토어를 함께 적어 주시면 빨리 도와드릴 수 있습니다.</li>
</ul>
<p><a href="../privacy/">개인정보처리방침</a></p>
</div>"""

SUPPORT_EN = f"""<div class="wrap doc">
<h1>Support</h1>
<p class="lead">For help with our games and apps, bug reports, or purchase and refund questions, email us. We reply within two business days.</p>
<div class="contact">Email: <a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
<h2>HoneySize</h2>
<ul>
<li>Your photos are converted on your device and never sent to a server. The internet is used only for ads.</li>
<li>Saved photos are in your photo library (on Android: Gallery › HoneySize album), and you can reopen them from Recent in the app.</li>
<li>Change ad privacy choices under Settings → Ad privacy settings in the app; on iOS, change tracking permission under Settings → Privacy &amp; Security → Tracking.</li>
<li>When you write to us, please include your device model, OS version and the store you got the app from.</li>
</ul>
<p><a href="../privacy/">Privacy Policy</a></p>
</div>"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for f in (ROOT / "src" / "img").iterdir():
        shutil.copy(f, OUT / "img" / f.name)
    # 사이트 루트에 그대로 둘 파일(구글 사이트 인증 HTML, 나중에 app-ads.txt)
    root_files = ROOT / "src" / "root"
    for f in (root_files.iterdir() if root_files.exists() else []):
        shutil.copy(f, OUT / f.name)
    # 브라우저에서 바로 하는 게임(원스토어 원플레이가 이 주소를 감싼다). 각 게임의 build_onestore.sh --site 가 채운다
    play = ROOT / "src" / "play"
    if play.exists():
        shutil.copytree(play, OUT / "play")
    w = lambda p, s: ((OUT / p).parent.mkdir(parents=True, exist_ok=True), (OUT / p).write_text(s))
    w("index.html", page("ko", f"{SITE['name_ko']} — 1인 게임 개발 스튜디오", "1인 게임 개발 스튜디오. 세컨즈 아웃, 라면 식는다.", HOME_KO, 0))
    w("en/index.html", page("en", f"{SITE['name_en']} — indie game studio", "A one-person game studio in Korea. Seconds Out, Ramen's Getting Cold.", HOME_EN, 1))
    w("privacy/index.html", page("ko", f"개인정보처리방침 — {SITE['name_ko']}", "꿀 스튜디오 게임의 개인정보처리방침", PRIV_KO, 1))
    w("en/privacy/index.html", page("en", f"Privacy Policy — {SITE['name_en']}", "Privacy policy for STUDIO GGULE games", PRIV_EN, 2))
    w("support/index.html", page("ko", f"고객 지원 — {SITE['name_ko']}", "꿀 스튜디오 게임·앱 고객 지원", SUPPORT_KO, 1))
    w("en/support/index.html", page("en", f"Support — {SITE['name_en']}", "Support for STUDIO GGULE games and apps", SUPPORT_EN, 2))
    w("404.html", NOT_FOUND)
    w("favicon.svg", FAVICON)
    w("CNAME", SITE["domain"])
    w(".nojekyll", "")
    w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: https://{SITE['domain']}/sitemap.xml\n")
    urls = ["", "en/", "privacy/", "en/privacy/", "support/", "en/support/"]
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>https://{SITE['domain']}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))


if __name__ == "__main__":
    main()
