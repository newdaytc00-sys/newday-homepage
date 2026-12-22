import sys
SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)

rep('<title>', '<meta name="robots" content="noindex">\n<title>[Draft] ')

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

rep('<header>', '<div class="ribbon">Design draft · Clients, certifications, equipment figures, testimonials and news are placeholders and will be replaced</div>\n<header>')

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
    e = '<span class="ex">Sample</span>' if ex else ''
    return f'''      <div class="sh">
        <div><div class="no caps">{kick}{e}</div><h2>{h}</h2></div>
        <p>{p}</p>
      </div>'''

CLIENTS = f'''  <section class="clients">
    <div class="wrap">
      <div class="top"><div class="caps">Trusted by<span class="ex">Sample</span></div><div class="caps">KR · CN · US · AU</div></div>
      <div class="logos">{LOGOS}</div>
    </div>
  </section>
'''
rep('  <section class="manifesto"', CLIENTS + '\n  <section class="manifesto"')

# factory specs
SPECS = [
 ('Garment sewing factory', [('Lines', '8'), ('Sewing machines', '160'), ('Monthly output', '120,000 pcs'), ('MOQ', '300 pcs / style')]),
 ('Denim factory', [('Lines', '5'), ('Washing', 'Stone · Enzyme · Laser'), ('Monthly output', '100,000 pcs'), ('MOQ', '500 pcs / style')]),
 ('Knit (sweater) factory', [('Knitting machines', '48 (Shima Seiki · Stoll)'), ('Gauge', '3G – 12G'), ('Monthly output', '80,000 pcs'), ('MOQ', '200 pcs / style')]),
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
{sh('Lead time', 'From first inquiry to shipping,<br>we commit to the schedule first', 'Timing depends on product and quantity. These are typical figures.')}
      <div class="table-wrap"><table class="lead-t">
        <tr><th>Quote reply</th><td class="big">24 hrs</td><td>Business days, after we receive your tech pack</td></tr>
        <tr><th>First sample</th><td class="big">7–10 days</td><td>Including pattern making and fabric check</td></tr>
        <tr><th>Revised sample</th><td class="big">5–7 days</td><td>Remade with your feedback</td></tr>
        <tr><th>Bulk production</th><td class="big">4–6 weeks</td><td>After sample approval and fabric arrival</td></tr>
        <tr><th>Reorder</th><td class="big">3–4 weeks</td><td>Same patterns and specs as before</td></tr>
      </table></div>
    </div>
  </section>

'''
BADGE = lambda t: f'<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="26" cy="26" r="18" fill="none" stroke="currentColor" stroke-width=".8" stroke-dasharray="2 2"/><text x="26" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="currentColor">{t}</text></svg>'
QUALITY = f'''  <section class="sec paper" id="quality">
    <div class="wrap">
{sh('Quality', 'Inspected three times,<br>shipped once', 'We inspect during sewing, after finishing and before shipping, and share the results in a report.')}
      <div class="quality">
        <div class="badges">
          <div class="badge">{BADGE('ISO')}<div><b>ISO 9001</b><span>Quality management system</span></div></div>
          <div class="badge">{BADGE('OEKO')}<div><b>OEKO-TEX® 100</b><span>Certified safe fabrics</span></div></div>
          <div class="badge">{BADGE('BSCI')}<div><b>amfori BSCI</b><span>Social compliance audit</span></div></div>
          <div class="badge">{BADGE('AQL')}<div><b>AQL 2.5</b><span>Final inspection standard</span></div></div>
        </div>
        <ol class="qc">
          <li><em>01</em><div><b>Inline inspection</b><p>Measurements and stitching checked on each line during sewing.</p></div><span>During sewing</span></li>
          <li><em>02</em><div><b>Finished goods check</b><p>Every piece checked for appearance, size and trims.</p></div><span>After finishing</span></li>
          <li><em>03</em><div><b>Final inspection</b><p>AQL sampling and a final check, followed by a report.</p></div><span>Before shipping</span></li>
        </ol>
      </div>
    </div>
  </section>

'''
GALLERY = f'''  <section class="sec" id="inside">
    <div class="wrap">
{sh('Inside the factory', 'See where<br>your clothes are made', 'From design and pattern to cutting, sewing, pressing, packing and dispatch, in 33 seconds.').replace('<span class="ex">Sample</span>', "")}
      <video class="tour" src="assets/factory.mp4" poster="assets/factory-poster.jpg" width="1280" height="720" controls muted loop playsinline preload="none" aria-label="Factory tour video"></video>
      <p class="tour-note">The photos below are sample images.</p>
      <div class="gallery">
        <figure class="w2 h2">{img('1589793463357-5fb813435467', 1000, 900)}<figcaption class="caps tr">Sewing line</figcaption></figure>
        <figure>{img('1692972622641-fe6bf95aaca7', 600, 500)}<figcaption class="caps tr">Thread room</figcaption></figure>
        <figure>{img('1645859724073-d9bff094b1c7', 600, 500)}<figcaption class="caps tr">Denim</figcaption></figure>
        <figure>{img('1786276479250-e5840e89742e', 600, 500)}<figcaption class="caps tr">Pattern &amp; sample</figcaption></figure>
        <figure>{img('1769981281734-4d8cf9fe7b75', 600, 500)}<figcaption class="caps tr">Finished goods</figcaption></figure>
        <figure class="w2">{img('1612685180089-1c0a0182d7ef', 1000, 500)}<figcaption class="caps tr">Knitting</figcaption></figure>
        <figure class="w2">{img('1534639077088-d702bcf685e7', 1000, 500)}<figcaption class="caps tr">Fabric</figcaption></figure>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec" id="strengths">', LEAD + QUALITY + GALLERY + '  <section class="sec" id="strengths">')

VOICES = f'''  <section class="sec paper" id="voices">
    <div class="wrap">
{sh('Voices', 'Brands that come back<br>say it best', 'What people at our partner brands tell us.')}
      <div class="voices">
        <blockquote><q>Sample feedback came back within a day, so we kept our season on schedule. The denim wash came out exactly the tone we asked for.</q><cite><b>Australian casualwear brand</b>Production manager</cite></blockquote>
        <blockquote><q>Small first run, no drama. They walked us through every fabric decision and the knitwear came out exactly to spec.</q><cite><b>US knitwear label</b>Founder</cite></blockquote>
        <blockquote><q>They took our small first order when we were just starting out. Now we place reorders with them every season.</q><cite><b>Korean womenswear brand</b>CEO</cite></blockquote>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec paper" id="market">', VOICES + '  <section class="sec" id="market">')

def thumb(i):
    return f'<div class="thumb">{img(i, 800, 500)}</div>'
NEWS = f'''  <section class="sec paper" id="news">
    <div class="wrap">
{sh('News', 'Latest from<br>Newday', 'Updates on equipment, certifications and factory visits.')}
      <div class="news">
        <a href="#news">{thumb('1612685180040-e120061d47e3')}<time class="caps">Nov 2026</time><h3>Knit factory adds 12 knitting machines, reaching 80,000 pcs a month</h3></a>
        <a href="#news">{thumb('1770795263937-cf927f63c001')}<time class="caps">Sep 2026</time><h3>Denim factory installs laser washing for lower-impact finishing</h3></a>
        <a href="#news">{thumb('1441984904996-e0b6ba687e04')}<time class="caps">Jun 2026</time><h3>Buyers from Australia and the US visit to plan 2027 S/S production</h3></a>
      </div>
    </div>
  </section>

'''
rep('  <section class="sec" id="faq">', NEWS + '  <section class="sec" id="faq">')

open(OUT, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
