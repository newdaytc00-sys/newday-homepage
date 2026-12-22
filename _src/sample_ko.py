import sys
SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)

rep('<title>', '<meta name="robots" content="noindex">\n<title>[시안] ')

CSS = r'''
.ribbon{background:var(--ink);color:var(--bg);text-align:center;font-size:12.5px;padding:8px 16px;letter-spacing:.02em}
.ex{display:inline-block;margin-left:10px;font-size:10.5px;letter-spacing:.12em;border:1px solid currentColor;padding:1px 7px;border-radius:99px;vertical-align:middle;opacity:.7}
.clients{padding:clamp(48px,6vw,88px) 0;border-bottom:1px solid var(--line)}
.clients .top{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:32px}
.logos{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);border-left:1px solid var(--line)}
.logos div{height:110px;display:grid;place-items:center;border-right:1px solid var(--line);border-bottom:1px solid var(--line);color:#5a564f;text-align:center;line-height:1.05}
@media(max-width:700px){.logos{grid-template-columns:repeat(2,minmax(0,1fr))}}
.spec{margin:18px 0 0;display:grid;grid-template-columns:auto 1fr;gap:8px 18px;font-size:14px;border-top:1px solid var(--line);padding-top:14px}
.spec dt{color:var(--muted)}.spec dd{margin:0;font-weight:600;text-align:right}
.lead-t{width:100%;border-collapse:collapse;border-top:1px solid var(--ink)}
.lead-t th,.lead-t td{text-align:left;padding:20px 12px 20px 0;border-bottom:1px solid var(--line);vertical-align:baseline}
.lead-t th{font-weight:600;font-size:16px;width:28%}
.lead-t td.big{font-family:var(--serif);font-variation-settings:"opsz" 18;font-size:clamp(26px,2.6vw,36px);white-space:nowrap}
.lead-t td{color:var(--muted)}
.table-wrap{overflow-x:auto}
.quality{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px 72px}
.badges{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.badge{border:1px solid var(--ink);padding:22px;display:flex;gap:16px;align-items:center;background:var(--bg)}
.badge svg{width:52px;height:52px;flex-shrink:0}
.badge b{display:block;font-size:15px}.badge span{font-size:13px;color:var(--muted)}
.qc{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.qc li{display:grid;grid-template-columns:64px 1fr auto;gap:16px;padding:20px 0;border-bottom:1px solid var(--line);align-items:baseline}
.qc em{font-family:var(--serif);font-style:normal;font-size:22px;font-variation-settings:"opsz" 18}
.qc b{font-weight:600}.qc p{color:var(--muted);font-size:14px;margin-top:4px}.qc span{font-size:13px;color:var(--muted)}
@media(max-width:860px){.quality{grid-template-columns:1fr}}
@media(max-width:520px){.badges{grid-template-columns:1fr}}
.tour{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#1b1a18}
.tour-note{margin:28px 0 12px;font-size:13px;opacity:.7}
.gallery{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:clamp(160px,17vw,240px);gap:12px}
.gallery figure{margin:0;position:relative;background:var(--paper);display:grid;place-items:center;overflow:hidden}
.gallery figure.w2{grid-column:span 2}.gallery figure.h2{grid-row:span 2}
.gallery figure.dark{background:#2a2925;color:#e4e0d8}
.gallery figure.denim{background:#243a6a;color:#e4e0d8}
.gallery img,.news .thumb img{width:100%;height:100%;object-fit:cover;display:block}
.gallery figcaption{z-index:1;color:#f2efe9!important;text-shadow:0 1px 8px rgba(0,0,0,.5)}
.gallery figure::after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 55%,rgba(0,0,0,.45))}
.gallery figcaption{position:absolute;left:14px;bottom:12px}
.gallery .dark figcaption,.gallery .denim figcaption{color:#cfcac0}
@media(max-width:760px){.gallery{grid-template-columns:repeat(2,minmax(0,1fr))}.gallery figure.w2{grid-column:span 2}}
.voices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,2.4vw,36px)}
.voices blockquote{margin:0;border-top:1px solid var(--ink);padding-top:24px;display:flex;flex-direction:column;gap:22px}
.voices q{font-size:clamp(17px,1.5vw,20px);line-height:1.6;quotes:"\201C" "\201D"}
.voices q::before{content:open-quote;font-family:var(--serif);font-size:56px;line-height:0;vertical-align:-.45em;margin-right:4px}
.voices q::after{content:""}
.voices cite{font-style:normal;font-size:14px;color:var(--muted)}
.voices cite b{display:block;color:var(--ink);font-weight:600}
@media(max-width:860px){.voices{grid-template-columns:1fr}}
.news{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,2.4vw,36px)}
.news a{text-decoration:none;display:block}
.news .thumb{aspect-ratio:16/10;display:grid;place-items:center;overflow:hidden}
.news .thumb svg{width:100%;height:100%}
.news time{display:block;margin-top:16px}
.news h3{font-size:18px;font-weight:600;margin-top:6px;line-height:1.45}
.news a:hover h3{text-decoration:underline}
@media(max-width:860px){.news{grid-template-columns:1fr}}
</style>'''
rep('\n</style>', CSS)

rep('<header>', '<div class="ribbon">디자인 시안입니다 · 거래처, 인증, 설비 수치, 후기, 소식은 모두 예시이며 실제 내용으로 바꿀 예정입니다</div>\n<header>')

# --- illustrations (line art, currentColor)
G = 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'
ILL = {
 'machine': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><path d="M18 98H142V108H18Z"/><path d="M30 98V44Q30 30 44 30H118Q132 30 132 44V60H112V50H54V98"/><path d="M118 60V82M114 82H122M118 82V90"/><circle cx="132" cy="48" r="10"/><path d="M60 98V70H100V98"/><path d="M70 30V20H82V30"/></g></svg>',
 'spools': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><path d="M30 30H56M30 100H56M34 30V100M52 30V100"/><path d="M34 44H52M34 54H52M34 64H52M34 74H52M34 84H52"/><path d="M68 40H94M68 100H94M72 40V100M90 40V100"/><path d="M72 52H90M72 62H90M72 72H90M72 82H90"/><path d="M106 22H132M106 100H132M110 22V100M128 22V100"/><path d="M110 36H128M110 46H128M110 56H128M110 66H128M110 76H128M110 86H128"/><path d="M128 60Q150 70 140 104" stroke-dasharray="3 3"/></g></svg>',
 'stack': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><rect x="28" y="76" width="104" height="18" rx="3"/><rect x="34" y="58" width="96" height="18" rx="3"/><rect x="26" y="40" width="102" height="18" rx="3"/><rect x="32" y="22" width="96" height="18" rx="3"/><path d="M34 85H126M40 67H124M32 49H122M38 31H122" stroke-dasharray="3 3" stroke-width="1.1"/></g></svg>',
 'knitter': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><path d="M14 70H146V82H14Z"/><path d="M22 70V62M30 70V62M38 70V62M46 70V62M54 70V62M62 70V62M70 70V62M78 70V62M86 70V62M94 70V62M102 70V62M110 70V62M118 70V62M126 70V62M134 70V62"/><path d="M56 30H104V56H56Z"/><path d="M64 30V20H96V30M80 56V62"/><path d="M24 82V104M136 82V104M18 104H142"/></g></svg>',
 'tape': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><circle cx="62" cy="60" r="34"/><circle cx="62" cy="60" r="12"/><path d="M62 94H142V80H72"/><path d="M80 94V88M88 94V86M96 94V88M104 94V86M112 94V88M120 94V86M128 94V88M136 94V86"/></g></svg>',
 'boxes': f'<svg viewBox="0 0 160 120" aria-hidden="true"><g {G}><path d="M18 56H78V104H18Z"/><path d="M18 56 30 44H90L78 56M90 44V92L78 104"/><path d="M48 56V70"/><path d="M84 66H142V104H84Z"/><path d="M84 66 96 54H154L142 66M154 54V92L142 104"/><path d="M113 66V80"/></g></svg>',
}

def img(i, w, h):
    return f'<img src="https://images.unsplash.com/photo-{i}?fit=crop&w={w}&h={h}&q=70&auto=format" alt="" loading="lazy" decoding="async">'

def logo(txt, style):
    return f'<div style="{style}">{txt}</div>'

LOGOS = ''.join([
    logo('MAISON<br>LUNE', 'font-family:var(--serif);font-size:24px;letter-spacing:.14em'),
    logo('northfield', 'font-weight:800;font-size:26px;letter-spacing:-.05em'),
    logo('ARC &amp; CO.', 'font-size:18px;letter-spacing:.32em;font-weight:500'),
    logo('Halden', 'font-family:var(--serif);font-style:italic;font-size:32px'),
    logo('SEOUL<br>DENIM LAB', 'font-weight:700;font-size:17px;letter-spacing:.08em'),
    logo('o/s studio', 'font-size:22px;font-weight:300;letter-spacing:.04em'),
    logo('KOAST', 'font-weight:900;font-size:30px;letter-spacing:.18em'),
    logo('Blue Wren', 'font-family:var(--serif);font-size:26px;letter-spacing:.02em'),
])

def sh(kick, h, p, ex=True):
    e = '<span class="ex">예시</span>' if ex else ''
    return f'''      <div class="sh">
        <div><div class="no caps">{kick}{e}</div><h2>{h}</h2></div>
        <p>{p}</p>
      </div>'''

CLIENTS = f'''  <section class="clients">
    <div class="wrap">
      <div class="top"><div class="caps">Trusted by · 함께하는 브랜드<span class="ex">예시</span></div><div class="caps">KR · CN · US · AU</div></div>
      <div class="logos">{LOGOS}</div>
    </div>
  </section>
'''
rep('  <section class="manifesto"', CLIENTS + '\n  <section class="manifesto"')

# factory specs
SPECS = [
 ('의류봉제공장', [('생산 라인', '8개 라인'), ('재봉 설비', '160대'), ('월 생산', '12만 장'), ('최소 수량', '스타일당 300장')]),
 ('데님공장', [('생산 라인', '5개 라인'), ('워싱', '스톤 · 효소 · 레이저'), ('월 생산', '10만 장'), ('최소 수량', '스타일당 500장')]),
 ('니트(스웨터)공장', [('편직기', '48대 (Shima Seiki · Stoll)'), ('게이지', '3G – 12G'), ('월 생산', '8만 장'), ('최소 수량', '스타일당 200장')]),
]
for name, rows in SPECS:
    dl = '<dl class="spec">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in rows) + '</dl>'
    rep(f'<h3>{name}</h3></div>', f'<h3>{name}</h3></div>', 1)
# insert dl after each plant's caps line
import re
parts = s.split('<article class="plant">')
assert len(parts) == 4
for i in range(1, 4):
    head, rest = parts[i].split('</article>', 1)
    rows = SPECS[i-1][1]
    dl = '<dl class="spec">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in rows) + '</dl>'
    parts[i] = head.rstrip() + '\n          ' + dl + '\n        </article>' + rest
s = '<article class="plant">'.join(parts)

# lead time + quality + gallery after process
LEAD = f'''  <section class="sec" id="leadtime">
    <div class="wrap">
{sh('Lead time · 주문 일정', '첫 문의부터 출고까지,<br>일정을 먼저 약속합니다', '일정은 품목과 수량에 따라 달라집니다. 아래는 일반적인 기준입니다.')}
      <div class="table-wrap"><table class="lead-t">
        <tr><th>견적 회신</th><td class="big">24시간</td><td>작업지시서 접수 후 영업일 기준</td></tr>
        <tr><th>1차 샘플</th><td class="big">7–10일</td><td>패턴 제작과 원단 확인 포함</td></tr>
        <tr><th>수정 샘플</th><td class="big">5–7일</td><td>피드백 반영 후 재제작</td></tr>
        <tr><th>본생산</th><td class="big">4–6주</td><td>샘플 확정과 원단 입고 이후</td></tr>
        <tr><th>리오더</th><td class="big">3–4주</td><td>기존 패턴과 사양 그대로 재생산</td></tr>
      </table></div>
    </div>
  </section>

'''
BADGE = lambda t: f'<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="26" cy="26" r="18" fill="none" stroke="currentColor" stroke-width=".8" stroke-dasharray="2 2"/><text x="26" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="currentColor">{t}</text></svg>'
QUALITY = f'''  <section class="sec paper" id="quality">
    <div class="wrap">
{sh('Quality · 품질 관리', '세 번 검사하고<br>한 번 내보냅니다', '봉제 중간, 완성 후, 출고 전 세 단계로 검품하고 결과를 리포트로 공유합니다.')}
      <div class="quality">
        <div class="badges">
          <div class="badge">{BADGE('ISO')}<div><b>ISO 9001</b><span>품질경영시스템</span></div></div>
          <div class="badge">{BADGE('OEKO')}<div><b>OEKO-TEX® 100</b><span>유해물질 안전 인증 원단 사용</span></div></div>
          <div class="badge">{BADGE('BSCI')}<div><b>amfori BSCI</b><span>사회적 책임 감사</span></div></div>
          <div class="badge">{BADGE('AQL')}<div><b>AQL 2.5</b><span>출고 검품 기준</span></div></div>
        </div>
        <ol class="qc">
          <li><em>01</em><div><b>인라인 검사</b><p>봉제 공정 중 라인별로 치수와 봉제 상태를 확인합니다.</p></div><span>공정 중</span></li>
          <li><em>02</em><div><b>완성품 검사</b><p>전 수량의 외관, 치수, 부자재를 검사합니다.</p></div><span>완성 후</span></li>
          <li><em>03</em><div><b>출고 검품</b><p>AQL 기준으로 샘플링해 최종 확인 후 리포트를 보냅니다.</p></div><span>출고 전</span></li>
        </ol>
      </div>
    </div>
  </section>

'''
GALLERY = f'''  <section class="sec" id="inside">
    <div class="wrap">
{sh('Inside the factory · 공장 안', '옷이 만들어지는<br>자리를 공개합니다', '디자인과 패턴부터 재단, 봉제, 다림질, 포장, 출고까지 33초 영상으로 보여드립니다.').replace('<span class="ex">예시</span>', "")}
      <video class="tour" src="assets/factory.mp4" poster="assets/factory-poster.jpg" width="1280" height="720" controls muted loop playsinline preload="none" aria-label="공장 소개 영상"></video>
      <p class="tour-note">아래 사진은 이해를 돕기 위한 예시입니다.</p>
      <div class="gallery">
        <figure class="w2 h2">{img('1589793463357-5fb813435467', 1000, 900)}<figcaption class="caps tr">Sewing line · 봉제 라인</figcaption></figure>
        <figure>{img('1692972622641-fe6bf95aaca7', 600, 500)}<figcaption class="caps tr">Thread room</figcaption></figure>
        <figure>{img('1645859724073-d9bff094b1c7', 600, 500)}<figcaption class="caps tr">Denim</figcaption></figure>
        <figure>{img('1786276479250-e5840e89742e', 600, 500)}<figcaption class="caps tr">Pattern &amp; sample</figcaption></figure>
        <figure>{img('1769981281734-4d8cf9fe7b75', 600, 500)}<figcaption class="caps tr">Finished goods</figcaption></figure>
        <figure class="w2">{img('1612685180089-1c0a0182d7ef', 1000, 500)}<figcaption class="caps tr">Knitting · 편직</figcaption></figure>
        <figure class="w2">{img('1534639077088-d702bcf685e7', 1000, 500)}<figcaption class="caps tr">Fabric · 원단</figcaption></figure>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec" id="strengths">', LEAD + QUALITY + GALLERY + '  <section class="sec" id="strengths">')

VOICES = f'''  <section class="sec paper" id="voices">
    <div class="wrap">
{sh('Voices · 고객의 이야기', '다시 찾는 브랜드가<br>가장 큰 증명입니다', '거래 브랜드 담당자들이 남긴 이야기입니다.')}
      <div class="voices">
        <blockquote><q>샘플 피드백이 하루 만에 돌아와서 시즌 일정을 지킬 수 있었습니다. 데님 워싱 톤도 처음 요청한 그대로 나왔어요.</q><cite><b>호주 캐주얼 브랜드</b>프로덕션 매니저</cite></blockquote>
        <blockquote><q>Small first run, no drama. They walked us through every fabric decision and the knitwear came out exactly to spec.</q><cite><b>US knitwear label</b>Founder</cite></blockquote>
        <blockquote><q>처음 브랜드를 시작할 때 소량으로 받아줘서 고마웠습니다. 지금은 매 시즌 리오더를 맡기고 있습니다.</q><cite><b>국내 여성복 브랜드</b>대표</cite></blockquote>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec paper" id="market">', VOICES + '  <section class="sec" id="market">')

def thumb(i):
    return f'<div class="thumb">{img(i, 800, 500)}</div>'
NEWS = f'''  <section class="sec paper" id="news">
    <div class="wrap">
{sh('News · 소식', '뉴데이트레이딩의<br>최근 소식', '설비, 인증, 공장 방문 소식을 전합니다.')}
      <div class="news">
        <a href="#news">{thumb('1612685180040-e120061d47e3')}<time class="caps">2026. 11</time><h3>니트공장 편직기 12대 증설, 월 생산 8만 장 체제로</h3></a>
        <a href="#news">{thumb('1770795263937-cf927f63c001')}<time class="caps">2026. 09</time><h3>데님공장 레이저 워싱 설비 도입, 친환경 가공 확대</h3></a>
        <a href="#news">{thumb('1441984904996-e0b6ba687e04')}<time class="caps">2026. 06</time><h3>호주·미국 바이어 공장 방문, 2027 S/S 생산 협의</h3></a>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec" id="faq">', NEWS + '  <section class="sec" id="faq">')

open(OUT, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
