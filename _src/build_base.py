import sys, os
from string import Template

OUT = sys.argv[1]

PAGE = Template(r'''<!DOCTYPE html>
<html lang="${lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
<meta name="description" content="${desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22%3E%3Crect width=%2264%22 height=%2264%22 fill=%22%231c1c1a%22/%3E%3Ctext x=%2232%22 y=%2247%22 text-anchor=%22middle%22 font-family=%22Georgia,serif%22 font-size=%2244%22 fill=%22%23e4e0d8%22%3EN%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:title" content="${title}">
<meta property="og:description" content="${desc}">
<meta property="og:url" content="${url}">
<meta property="og:site_name" content="Newday Trading Company">
<meta property="og:image" content="https://newdaytc.com/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="${url}">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://images.unsplash.com">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"㈜뉴데이트레이딩컴퍼니","alternateName":"Newday Trading Company","url":"https://newdaytc.com/","logo":"https://newdaytc.com/assets/apple-touch-icon.png","email":"info@newdaytc.com","telephone":"+82-1600-9593","foundingDate":"2009","address":{"@type":"PostalAddress","streetAddress":"초월읍 무갑길23번길 41","addressLocality":"광주시","addressRegion":"경기도","addressCountry":"KR"}}</script>
<link rel="alternate" hreflang="ko" href="https://newdaytc.com/">
<link rel="alternate" hreflang="en" href="https://newdaytc.com/en.html">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,400;6..96,500&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
/* D안 에디토리얼: 베이지 바탕, 먹색 글자, 세리프 대형 타이포, 작은 대문자 캡션. 색은 쓰지 않고 원단 스와치만 색을 가진다 */
:root{color-scheme:light;--bg:#e4e0d8;--paper:#f2efe9;--ink:#1c1c1a;--muted:#4a4741;--soft:#6a665e;--line:rgba(28,28,26,.22);
  --serif:"Bodoni Moda","Didot","Bodoni 72",Georgia,serif;--sans:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px;scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 var(--sans);letter-spacing:-.01em;-webkit-font-smoothing:antialiased;overflow-x:clip;word-break:${wb}}
a{color:inherit}
:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
h1,h2,h3{margin:0;font-weight:500;text-wrap:balance}
p{margin:0}
.wrap{max-width:1328px;margin:0 auto;padding:0 clamp(18px,4vw,56px)}
.caps{font-size:12.5px;letter-spacing:.04em;text-transform:uppercase;line-height:1.9;color:var(--muted)}
html[lang=en] .caps,.tr{font-size:11.5px;letter-spacing:.16em}
.word,.stats b,.steps em,.plant .t em,.strengths em,.countries b,.f-word,.logo,.sh .no b{font-variation-settings:"opsz" 18}

header{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
.nav{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;min-height:64px}
.nav ul{display:flex;gap:26px;list-style:none;margin:0;padding:0}
.nav a{text-decoration:none}
.nav ul a:hover,.nav .r a:hover{color:var(--soft)}
.logo{font-family:var(--serif);font-size:24px;letter-spacing:.06em;text-decoration:none}
.nav .r{display:flex;gap:22px;align-items:center;justify-content:flex-end}
.nav .q{border-bottom:1px solid var(--ink);padding-bottom:1px}
@media(max-width:900px){.nav ul{display:none}.nav{grid-template-columns:auto 1fr}.nav .r{gap:16px}}

.hero{padding-top:clamp(12px,2vw,24px)}
.stage{position:relative;height:clamp(520px,52vw,720px);container-type:inline-size}
.word{position:absolute;left:0;right:0;top:19%;text-align:center;font-family:var(--serif);font-weight:500;font-size:21cqw;line-height:1;letter-spacing:.02em;margin:0;user-select:none}
.pic{position:absolute;left:50%;top:3%;bottom:6%;width:clamp(200px,28vw,400px);transform:translateX(-50%);margin:0;overflow:hidden;box-shadow:0 30px 60px -30px rgba(28,28,26,.55)}
.pic svg,.pic img{display:block;width:100%;height:100%;object-fit:cover}
.pic figcaption{position:absolute;left:0;right:0;bottom:0;padding:14px 16px;color:#f2efe9;background:linear-gradient(transparent,rgba(10,16,34,.55))}
.pic figcaption.caps{color:#f2efe9}
.c-l{position:absolute;left:0;top:4%}
.c-r{position:absolute;right:0;top:4%;text-align:right}
.copy{position:absolute;left:0;bottom:6%;width:min(390px,30vw)}
.copy h1{font-size:clamp(24px,2.3vw,32px);line-height:1.4;letter-spacing:-.025em}
.copy p{margin-top:14px;font-size:15px;color:var(--muted)}
.cta{position:absolute;right:0;bottom:7%;display:flex;align-items:center;gap:14px;text-decoration:none;font-size:12px;letter-spacing:.16em;text-transform:uppercase}
.cta i{width:48px;height:48px;border-radius:50%;background:var(--ink);color:var(--bg);display:grid;place-items:center;font-style:normal;font-size:18px;letter-spacing:0;transition:transform .2s}
.cta:hover i{transform:translateX(4px)}
@media(max-width:820px){
  .stage{height:auto;display:flex;flex-direction:column;align-items:center;padding-bottom:40px}
  .c-l,.c-r,.word,.copy,.cta{position:static;transform:none}
  .c-l,.c-r{display:none}
  .word{order:1;font-size:18.5vw;margin-top:28px}
  .copy{order:3;width:100%;margin-top:32px}
  .cta{order:4;align-self:flex-start;margin-top:24px}
}

.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--ink)}
.stats div{padding:26px 0 30px}
.stats div+div{padding-left:24px;border-left:1px solid var(--line)}
.stats b{display:block;font-family:var(--serif);font-weight:500;font-size:clamp(34px,3.4vw,48px);line-height:1;font-variant-numeric:lining-nums}
.stats span{display:block;margin-top:12px}
@media(max-width:700px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.stats div:nth-child(3){padding-left:0;border-left:0}.stats div:nth-child(n+3){border-top:1px solid var(--line)}}

.sec{padding:clamp(72px,9vw,140px) 0}
.sec.paper{background:var(--paper)}
.sh{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 64px;align-items:end;margin-bottom:clamp(40px,5vw,72px)}
.sh .no{display:flex;gap:14px;align-items:baseline;margin-bottom:18px}
.sh .no b{font-family:var(--serif);font-weight:500;font-size:18px;color:var(--ink);letter-spacing:0}
.sh h2{font-size:clamp(28px,3.4vw,46px);line-height:1.25;letter-spacing:-.03em}
.sh p{color:var(--muted);max-width:34em}
@media(max-width:820px){.sh{grid-template-columns:1fr}}

.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid var(--ink)}
.steps li{padding:22px 18px 0 0}
.steps li+li{padding-left:18px;border-left:1px solid var(--line)}
.steps em{display:block;font-family:var(--serif);font-style:normal;font-size:30px;line-height:1;margin-bottom:22px}
.steps b{display:block;font-weight:600;font-size:16px}
.steps span{display:block;color:var(--muted);font-size:14px;margin-top:6px}
@media(max-width:980px){.steps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:32px}.steps li:nth-child(4){padding-left:0;border-left:0}}
@media(max-width:560px){.steps{grid-template-columns:1fr}.steps li,.steps li+li{padding:18px 0;border-left:0;border-bottom:1px solid var(--line);display:grid;grid-template-columns:56px 1fr}.steps em{margin:0;grid-row:span 2;font-size:24px}}

.plants{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,2.4vw,36px)}
.plant figure{margin:0;aspect-ratio:4/5;overflow:hidden}
.plant svg,.plant img{display:block;width:100%;height:100%;object-fit:cover}
.plant .t{display:flex;gap:14px;align-items:baseline;margin-top:22px;padding-top:16px;border-top:1px solid var(--ink)}
.plant .t em{font-family:var(--serif);font-style:normal;font-size:20px}
.plant h3{font-size:20px;font-weight:600;letter-spacing:-.02em}
.plant p{color:var(--muted);margin-top:10px}
.plant .caps{margin-top:12px}
@media(max-width:820px){.plants{grid-template-columns:1fr}.plant figure{aspect-ratio:16/9}}

.strengths{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px;border-top:1px solid var(--ink);padding-top:28px}
.strengths em{display:block;font-family:var(--serif);font-style:normal;font-size:22px;margin-bottom:18px}
.strengths h3{font-size:18px;font-weight:600}
.strengths p{color:var(--muted);font-size:15px;margin-top:8px}
@media(max-width:900px){.strengths{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.strengths{grid-template-columns:1fr;gap:28px}}

.countries{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.countries li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:18px 0;border-bottom:1px solid var(--line)}
.countries b{font-family:var(--serif);font-weight:400;font-size:clamp(40px,6.4vw,92px);line-height:1.05;letter-spacing:-.01em}
.countries span{text-align:right}

.contact{background:var(--ink);color:var(--paper)}
.contact .caps,.contact .sh p{color:#b9b4ab}
.contact .sh .no b{color:var(--paper)}
.c-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:48px 72px;align-items:start}
.c-grid h2{font-size:clamp(28px,3.2vw,44px);line-height:1.25;letter-spacing:-.03em}
.c-grid .desc{color:#b9b4ab;margin-top:18px;max-width:30em}
dl.info{margin:36px 0 0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px 28px;border-top:1px solid rgba(242,239,233,.25);padding-top:24px}
dl.info dt{padding-top:2px}
dl.info dd{margin:0;font-variant-numeric:tabular-nums}
dl.info a{color:var(--paper)}
form{background:var(--bg);color:var(--ink);padding:clamp(22px,3vw,36px);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
form .full{grid-column:1/-1}
label{display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:600}
input,select,textarea{font:inherit;font-size:16px;font-weight:400;color:var(--ink);background:transparent;border:0;border-bottom:1px solid rgba(28,28,26,.45);border-radius:0;padding:10px 2px;min-height:46px;width:100%}
select{background:transparent}
input:focus,select:focus,textarea:focus{outline:none;border-bottom:2px solid var(--ink)}
textarea{min-height:110px;resize:vertical}
.btn{display:inline-flex;align-items:center;gap:12px;min-height:50px;padding:0 26px;border-radius:999px;background:var(--ink);color:var(--bg);border:0;font:inherit;font-weight:600;cursor:pointer}
.btn:hover{background:#38372f}
.msg{grid-column:1/-1;font-size:14px;padding:12px 14px;background:var(--paper);border-left:2px solid var(--ink)}
@media(max-width:860px){.c-grid{grid-template-columns:1fr}}
@media(max-width:520px){form{grid-template-columns:1fr}}

footer{background:var(--ink);color:#b9b4ab;padding:0 0 40px;font-size:14px}
.f-word{font-family:var(--serif);font-weight:500;font-size:clamp(64px,17vw,250px);line-height:.9;color:var(--paper);letter-spacing:.02em;border-top:1px solid rgba(242,239,233,.2);padding-top:40px;margin:0}
.f-grid{display:grid;grid-template-columns:minmax(0,1.6fr) repeat(2,minmax(0,1fr));gap:28px;margin-top:40px}
footer h4{margin:0 0 10px;color:var(--paper);font-size:14px;font-weight:600}
footer ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}
footer a{text-decoration:none}
footer a:hover{color:var(--paper)}
.f-bot{margin-top:36px;padding-top:20px;border-top:1px solid rgba(242,239,233,.15)}
@media(max-width:700px){.f-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.f-grid>div:first-child{grid-column:1/-1}}
.manifesto{padding:clamp(80px,10vw,160px) 0}
.manifesto .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr);gap:24px 64px}
.manifesto h2{font-size:clamp(32px,4.6vw,66px);line-height:1.18;letter-spacing:-.035em}
.manifesto p{color:var(--muted);max-width:32em;margin-top:28px;font-size:17px}
@media(max-width:820px){.manifesto .wrap{grid-template-columns:1fr}}
.marquee{overflow:hidden;border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);padding:18px 0;white-space:nowrap}
.marquee div{display:inline-flex;animation:mq 48s linear infinite}
.marquee span{font-family:var(--serif);font-variation-settings:"opsz" 18;font-size:clamp(28px,3.4vw,50px);line-height:1.1;padding-right:.6em}
@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.marquee div{animation:none}}
.products{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,28px)}
.products figure{margin:0}
.products .art{aspect-ratio:1/1;background:var(--paper);display:grid;place-items:center}
.products .art svg{width:52%;height:auto;filter:drop-shadow(0 14px 18px rgba(28,28,26,.18))}
.products .art{background:radial-gradient(circle at 50% 42%,#fbfaf7 0,var(--paper) 62%)}
.products .art.photo{aspect-ratio:4/5;overflow:hidden;background:#cfc9bf}
.products .art.photo img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s ease}
.products figure:hover .art.photo img{transform:scale(1.04)}
.products figcaption{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-top:14px}
.products figcaption b{font-size:17px;font-weight:600}
@media(max-width:700px){.products{grid-template-columns:repeat(2,minmax(0,1fr))}.products figcaption{flex-direction:column;gap:2px}}
.faq{border-top:1px solid var(--ink)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:24px;padding:24px 0;font-size:clamp(17px,1.6vw,20px);font-weight:600}
.faq summary::-webkit-details-marker{display:none}
.faq summary i{font-style:normal;font-family:var(--serif);font-size:28px;line-height:1;transition:transform .2s}
.faq details[open] summary i{transform:rotate(45deg)}
.faq details p{color:var(--muted);max-width:46em;padding:0 0 26px}
.chk{margin-top:36px;border-top:1px solid rgba(242,239,233,.25);padding-top:24px}
.chk ol{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:10px}
.chk li{display:flex;gap:16px;align-items:baseline}
.chk em{font-family:var(--serif);font-style:normal;font-variation-settings:"opsz" 18;color:#b9b4ab;min-width:24px}
.maps{display:flex;gap:20px;margin-top:18px;font-size:14px}
.maps a{color:var(--paper)}
.totop{position:fixed;right:clamp(16px,2.4vw,32px);bottom:calc(clamp(16px,2.4vw,32px) + 64px);z-index:60;width:52px;height:52px;border-radius:50%;border:0;background:var(--ink);color:var(--bg);display:grid;place-items:center;cursor:pointer;box-shadow:0 10px 24px -10px rgba(28,28,26,.6);opacity:0;visibility:hidden;transform:translateY(12px);transition:opacity .25s,transform .25s,visibility .25s,background .2s}
.totop.show{opacity:1;visibility:visible;transform:none}
.totop:hover{background:#000}
.totop:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.totop svg{width:20px;height:20px}
.chat-btn{position:fixed;right:clamp(16px,2.4vw,32px);bottom:clamp(16px,2.4vw,32px);z-index:61;width:56px;height:56px;border-radius:50%;border:0;background:var(--ink);color:var(--bg);display:grid;place-items:center;cursor:pointer;box-shadow:0 12px 28px -10px rgba(28,28,26,.65);transition:transform .2s,background .2s}
.chat-btn:hover{background:#000;transform:translateY(-2px)}
.chat-btn:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.chat-btn svg{width:26px;height:26px}
.chat{position:fixed;right:clamp(16px,2.4vw,32px);bottom:calc(clamp(16px,2.4vw,32px) + 70px);z-index:62;width:min(360px,calc(100vw - 32px));max-height:calc(100vh - 120px);overflow:auto;background:var(--paper);border:1px solid var(--ink);box-shadow:0 30px 60px -30px rgba(28,28,26,.55)}
.chat[hidden]{display:none}
.chat-hd{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding:18px 20px 14px;background:var(--ink);color:var(--bg)}
.chat-hd b{font-size:17px}
.chat-hd p{font-size:13px;color:#cfcac0;margin-top:4px;line-height:1.5}
.chat-x{background:none;border:0;color:var(--bg);font-size:26px;line-height:1;cursor:pointer;padding:0 2px}
#chat-form{display:grid;grid-template-columns:1fr;gap:12px;padding:16px 20px 6px;margin:0}
#chat-form label{display:grid;gap:4px;font-size:12.5px;font-weight:600;color:var(--muted)}
#chat-form input,#chat-form textarea{font:inherit;font-size:15px;font-weight:400;color:var(--ink);background:transparent;border:0;border-bottom:1px solid var(--line);padding:6px 0;border-radius:0;resize:vertical}
#chat-form input:focus,#chat-form textarea:focus{outline:none;border-bottom-color:var(--ink)}
#chat-form .btn{justify-self:start;margin-top:4px}
#chat-out{font-size:13.5px;color:var(--ink);margin:0}
.chat-ln{display:flex;flex-wrap:wrap;gap:6px 16px;padding:12px 20px 18px;font-size:13.5px;border-top:1px solid var(--line);margin-top:10px}
.chat-ln a{color:var(--ink)}
@media (prefers-reduced-motion:reduce){.totop{transition:none}}
</style>
</head>
<body>

<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <pattern id="twill" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-28)">
      <rect width="10" height="10" fill="#243a6a"/><rect width="10" height="4" fill="#2f4a80"/><rect y="4" width="10" height="1" fill="#4a6299" opacity=".55"/>
    </pattern>
    <pattern id="knit" width="16" height="14" patternUnits="userSpaceOnUse">
      <rect width="16" height="14" fill="#9b968c"/>
      <path d="M0 0l8 11L16 0" fill="none" stroke="#b3ada2" stroke-width="5"/>
      <path d="M0 0l8 11L16 0" fill="none" stroke="#86817a" stroke-width="1"/>
    </pattern>
    <pattern id="oxford" width="6" height="6" patternUnits="userSpaceOnUse">
      <rect width="6" height="6" fill="#d3d6dc"/><rect width="3" height="3" fill="#eceef1"/><rect x="3" y="3" width="3" height="3" fill="#bfc4cc"/>
    </pattern>
    <linearGradient id="shade" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/>
    </linearGradient>
    <symbol id="g-shirt" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M40 20 52 14 60 24 68 14 80 20 104 36 96 58 86 52V128H34V52L24 58 16 36Z"/><path d="M52 14 60 32 68 14M60 32V128"/><circle cx="60" cy="46" r="1.6"/><circle cx="60" cy="64" r="1.6"/><circle cx="60" cy="82" r="1.6"/><circle cx="60" cy="100" r="1.6"/><path d="M68 56h10v12H68z"/></g></symbol>
    <symbol id="g-dress" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M46 10v10M74 10v10"/><path d="M46 20Q60 34 74 20L78 52 98 130H22L42 52Z"/><path d="M42 52Q60 58 78 52M52 58 46 130M68 58 74 130"/></g></symbol>
    <symbol id="g-coat" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M42 14 60 22 78 14 98 26 108 122 94 124 90 64V130H30V64L26 124 12 122 22 26Z"/><path d="M42 14 54 62 60 130M78 14 66 62 60 72"/><circle cx="66" cy="84" r="2"/><circle cx="66" cy="104" r="2"/><path d="M34 92h14M72 92h14"/></g></symbol>
    <symbol id="g-jeans" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M32 10H88L94 130H68L60 54 52 130H26Z"/><path d="M32 22H88M60 22V50Q60 54 56 56M38 22Q42 36 54 32M82 22Q78 36 66 32M48 22V14M72 22V14"/><path d="M28 118H50M70 118H92" stroke-dasharray="2 3"/></g></symbol>
    <symbol id="g-djacket" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M40 18 60 26 80 18 104 32 100 104 88 102V116H32V102L20 104 16 32Z"/><path d="M40 18 52 30 60 26 68 30 80 18M60 26V116M32 104H88"/><path d="M38 44H54V58H38ZM66 44H82V58H66ZM38 50H54M66 50H82"/><path d="M46 36V44M74 36V44" stroke-dasharray="2 3"/></g></symbol>
    <symbol id="g-sweater" viewBox="0 0 120 140"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><path d="M42 18Q60 32 78 18L104 30 102 112 88 112V126H32V112L18 112 16 30Z"/><path d="M45 21Q60 36 75 21M32 118H88M20 106H32M88 106H100"/><path d="M50 62l4 6 4-6M62 62l4 6 4-6M56 76l4 6 4-6M44 76l4 6 4-6M68 76l4 6 4-6" stroke-width="1.2"/></g></symbol>
    <pattern id="twill-s" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)"><rect width="3" height="3" fill="#24396a"/><rect width="3" height="1.2" fill="#30497f"/><rect y="1.2" width="3" height=".35" fill="#5670a6" opacity=".6"/></pattern>
    <pattern id="twill-l" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)"><rect width="3" height="3" fill="#5b78a8"/><rect width="3" height="1.2" fill="#6c88b6"/><rect y="1.2" width="3" height=".35" fill="#9fb4d4" opacity=".7"/></pattern>
    <pattern id="oxford-s" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="#dfe6ef"/><rect width="1" height="1" fill="#f4f7fa"/><rect x="1" y="1" width="1" height="1" fill="#c9d3e0"/></pattern>
    <pattern id="knit-s" width="5" height="4.4" patternUnits="userSpaceOnUse"><rect width="5" height="4.4" fill="#d9cdb5"/><path d="M0 0l2.5 3.4L5 0" fill="none" stroke="#e8dfcc" stroke-width="1.6"/><path d="M0 0l2.5 3.4L5 0" fill="none" stroke="#bfb196" stroke-width=".35"/></pattern>
    <pattern id="crepe-s" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="#2a2926"/><rect width="1" height="1" fill="#33312d"/></pattern>
    <pattern id="wool-s" width="2.4" height="2.4" patternUnits="userSpaceOnUse"><rect width="2.4" height="2.4" fill="#b59a74"/><path d="M0 2.4L2.4 0" stroke="#a68a64" stroke-width=".5"/></pattern>
    <linearGradient id="gshade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></linearGradient>
  </defs>
</svg>

<header>
  <nav class="wrap nav caps" aria-label="${navlabel}">
    <ul>
      <li><a href="#plants">${m_plants}</a></li>
      <li><a href="#process">${m_process}</a></li>
      <li><a href="#market">${m_market}</a></li>
      <li><a href="#faq">FAQ</a></li>
    </ul>
    <a class="logo" href="#top" aria-label="${logolabel}">Newday</a>
    <div class="r">
      <a href="${other}" lang="${otherlang}" hreflang="${otherlang}">${othername}</a>
      <a class="q" href="#contact">${m_quote}</a>
    </div>
  </nav>
</header>

<main id="top">
  <section class="hero wrap">
    <div class="stage">
      <p class="word" aria-hidden="true">NEWDAY</p>
      <div class="c-l caps tr">· Sewing<br>· Denim<br>· Knitwear<br>· OEM / ODM</div>
      <div class="c-r caps tr">Since 2009<br>Gwangju, Korea</div>
      <div class="copy">
        <h1>${h1}</h1>
        <p>${lead}</p>
      </div>
      <a class="cta" href="#contact">${cta} <i aria-hidden="true">→</i></a>
    </div>
    <div class="stats">
      <div><b>2009</b><span class="caps">${s1}</span></div>
      <div><b>300K</b><span class="caps">${s2}</span></div>
      <div><b>200</b><span class="caps">${s3}</span></div>
      <div><b>10+</b><span class="caps">${s4}</span></div>
    </div>
  </section>

  <section class="manifesto" aria-labelledby="man-h">
    <div class="wrap">
      <div class="caps tr">Our approach</div>
      <div><h2 id="man-h">${man_h}</h2><p>${man_p}</p></div>
    </div>
  </section>

  <section class="sec paper" id="plants">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>01</b>${k_plants}</div><h2>${h_plants}</h2></div>
        <p>${p_plants}</p>
      </div>
      <div class="plants">
${plants}
      </div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><div>${mq}${mq}</div></div>

  <section class="sec" id="products">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>02</b>${k_prod}</div><h2>${h_prod}</h2></div>
        <p>${p_prod}</p>
      </div>
      <div class="products">
${products}
      </div>
    </div>
  </section>

  <section class="sec paper" id="process">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>03</b>${k_process}</div><h2>${h_process}</h2></div>
        <p>${p_process}</p>
      </div>
      <ol class="steps">
${steps}
      </ol>
    </div>
  </section>

  <section class="sec" id="strengths">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>04</b>${k_str}</div><h2>${h_str}</h2></div>
        <p>${p_str}</p>
      </div>
      <div class="strengths">
${strengths}
      </div>
    </div>
  </section>

  <section class="sec paper" id="market">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>05</b>${k_market}</div><h2>${h_market}</h2></div>
        <p>${p_market}</p>
      </div>
      <ul class="countries">
${countries}
      </ul>
    </div>
  </section>

  <section class="sec" id="faq">
    <div class="wrap">
      <div class="sh">
        <div><div class="no caps"><b>06</b>FAQ${k_faq}</div><h2>${h_faq}</h2></div>
        <p>${p_faq}</p>
      </div>
      <div class="faq">
${faq}
      </div>
    </div>
  </section>

  <section class="sec contact" id="contact">
    <div class="wrap c-grid">
      <div>
        <div class="sh" style="margin:0;display:block"><div class="no caps"><b>07</b>${k_contact}</div></div>
        <h2>${h_contact}</h2>
        <p class="desc">${p_contact}</p>
        <dl class="info">
${info}
        </dl>
        <div class="maps">${maps}</div>
        <div class="chk">
          <div class="caps">${chk_h}</div>
          <ol>
${chk}
          </ol>
        </div>
      </div>
      <form id="quote" novalidate>
        <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
${form}
        <div class="full"><button class="btn" type="submit">${send} <span aria-hidden="true">→</span></button></div>
        <p class="msg" id="q-out" hidden></p>
      </form>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <p class="f-word" aria-hidden="true">Newday</p>
    <div class="f-grid">
      <div>
        <h4>${f_name}</h4>
        <p>${f_info}</p>
      </div>
      <div><h4>${f_h1}</h4><ul>${f_l1}</ul></div>
      <div><h4>${f_h2}</h4><ul>${f_l2}</ul></div>
    </div>
    <div class="f-bot">© 2026 Newday Trading Company. All rights reserved.</div>
  </div>
</footer>

<div class="chat" id="chat" role="dialog" aria-labelledby="chat-h" hidden>
  <div class="chat-hd"><div><b id="chat-h">${ch_title}</b><p>${ch_sub}</p></div><button class="chat-x" type="button" aria-label="${ch_close}">×</button></div>
  <form id="chat-form" novalidate>
    <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
    <label>${ch_company}<input name="company" autocomplete="organization" maxlength="100"></label>
    <label>${ch_name}<input name="name" autocomplete="name" maxlength="50"></label>
    <label>${ch_contact}<input name="contact" autocomplete="email" maxlength="100" placeholder="name@brand.com"></label>
    <label>${ch_msg}<textarea name="message" rows="3" maxlength="3000"></textarea></label>
    <button class="btn" type="submit">${ch_send} <span aria-hidden="true">→</span></button>
    <p class="msg" id="chat-out" aria-live="polite" hidden></p>
  </form>
  <div class="chat-ln">${ch_links}</div>
</div>
<button class="chat-btn" type="button" aria-label="${ch_open}" title="${ch_open}" aria-controls="chat" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M4 14h3v5H5a1 1 0 0 1-1-1zM20 14h-3v5h2a1 1 0 0 0 1-1z"/><path d="M17 19q0 2-4 2h-1"/></svg></button>
<button class="totop" type="button" aria-label="${totop}" title="${totop}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script>
{
  const tour = document.querySelector('.tour');
  if (tour && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let started = false;
    new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) tour.pause();
      else if (!started) { started = true; tour.play().catch(() => {}); }
    }, { threshold: .4 }).observe(tour);
  }
}
{
  const tt = document.querySelector('.totop');
  const onScroll = () => tt.classList.toggle('show', scrollY > 600);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  tt.addEventListener('click', () => { scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); });
}
{
  const f = document.getElementById('quote');
  const v = id => document.getElementById(id).value.trim();
  const L = ${jslabels};
  const API = 'https://erp.newdaytc.com/api/public/inquiries';
  async function send(data, out, btn, onOk) {
    out.hidden = false;
    if (data._honey) return;
    if (!data.company || !data.name) { out.textContent = L.need; return; }
    Object.assign(data, { lang: document.documentElement.lang === 'en' ? 'en' : 'ko', page: location.href.slice(0, 300) });
    btn.disabled = true; out.textContent = L.sending;
    let why = '';
    try {
      const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 20000);
      const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data), signal: ctl.signal });
      clearTimeout(t);
      const j = await r.json().catch(() => ({}));
      if (r.status === 201 && j.ok) { out.textContent = L.ok; onOk(); return; }
      if (r.status === 429) { out.textContent = L.rate; return; }
      why = j.error || String(r.status);
    } catch (err) { why = err.name === 'AbortError' ? 'timeout' : 'network'; }
    finally { btn.disabled = false; }
    const body = Object.entries(data).filter(([k, x]) => x && !k.startsWith('_') && k !== 'page').map(([k, x]) => k + ': ' + x).join('\n');
    out.innerHTML = '';
    const a = document.createElement('a');
    a.href = 'mailto:info@newdaytc.com?subject=' + encodeURIComponent(L.subj + ' ' + data.company) + '&body=' + encodeURIComponent(body);
    a.textContent = 'info@newdaytc.com';
    out.append(L.fail + ' ', a, ' (' + why + ')');
  }
  f.addEventListener('submit', e => {
    e.preventDefault();
    send({ company: v('q-company'), name: v('q-name'), contact: v('q-phone'), product_type: v('q-type'), fabric: v('q-mat'),
           quantity: v('q-qty'), due: v('q-due'), message: v('q-msg'), source: 'form', _honey: f.elements._honey.value },
         document.getElementById('q-out'), f.querySelector('button[type=submit]'), () => f.reset());
  });
  const cb = document.querySelector('.chat-btn'), cp = document.getElementById('chat'), cf = document.getElementById('chat-form');
  const setOpen = open => { cp.hidden = !open; cb.setAttribute('aria-expanded', open); if (open) cf.elements.company.focus(); };
  cb.addEventListener('click', () => setOpen(cp.hidden));
  cp.querySelector('.chat-x').addEventListener('click', () => { setOpen(false); cb.focus(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !cp.hidden) { setOpen(false); cb.focus(); } });
  cp.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => setOpen(false)));
  cf.addEventListener('submit', e => {
    e.preventDefault();
    const g = n => cf.elements[n].value.trim();
    send({ company: g('company'), name: g('name'), contact: g('contact'), message: g('message'), source: 'chat', _honey: g('_honey') },
         document.getElementById('chat-out'), cf.querySelector('button[type=submit]'), () => cf.reset());
  });
}
</script>
</body>
</html>
''')

PAT = {'oxford': 'url(#oxford)', 'twill': 'url(#twill)', 'knit': 'url(#knit)'}

PLANT_IMG = {
    'oxford': 'https://images.unsplash.com/photo-1630930678172-63343537a00a?fit=crop&w=800&h=1000&q=72&auto=format',
    'twill': 'https://images.unsplash.com/photo-1531169509526-f8f1fdaa4a67?fit=crop&w=800&h=1000&q=72&auto=format',
    'knit': 'https://images.unsplash.com/photo-1612685180313-bdfe1d6896cd?fit=crop&w=800&h=1000&q=72&auto=format',
}

def plants(items):
    out = []
    for i, (pat, name, desc, prod) in enumerate(items, 1):
        out.append(f'''        <article class="plant">
          <figure><img src="{PLANT_IMG[pat]}" alt="" loading="lazy" decoding="async"></figure>
          <div class="t"><em>0{i}</em><h3>{name}</h3></div>
          <p>{desc}</p>
          <div class="caps tr">{prod}</div>
        </article>''')
    return '\n'.join(out)

def steps(items):
    return '\n'.join(f'        <li><em>0{i}</em><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(items, 1))

def strengths(items):
    return '\n'.join(f'        <div><em>0{i}</em><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(items, 1))

def countries(items):
    return '\n'.join(f'        <li><b>{a}</b><span class="caps">{b}</span></li>' for a, b in items)

def info(items):
    return '\n'.join(f'          <dt class="caps">{a}</dt><dd>{b}</dd>' for a, b in items)

def form(items, types):
    out = []
    for cls, label, el in items:
        c = f' class="{cls}"' if cls else ''
        out.append(f'        <label{c}>{label}{el}</label>')
    return '\n'.join(out).replace('__TYPES__', ''.join(f'<option>{t}</option>' for t in types))

def links(items):
    return ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in items)

GARMENTS = {
 'shirt': ('url(#oxford-s)', '#8f9bb0', 'M40 20 52 14 60 24 68 14 80 20 104 36 96 58 86 52V128H34V52L24 58 16 36Z',
           '<path d="M52 14 60 32 68 14M60 32V128M68 56h10v12H68z"/><circle cx="60" cy="46" r="1.4"/><circle cx="60" cy="64" r="1.4"/><circle cx="60" cy="82" r="1.4"/><circle cx="60" cy="100" r="1.4"/><path d="M24 58 16 36M96 58 104 36" stroke-width="2.4" stroke="#c9d3e0"/>'),
 'dress': ('url(#crepe-s)', '#5a5852', 'M46 20Q60 34 74 20L78 52 98 130H22L42 52Z',
           '<path d="M46 20V9M74 20V9" stroke="#2a2926" stroke-width="2"/><path d="M42 52Q60 58 78 52M52 58 46 130M68 58 74 130"/>'),
 'coat': ('url(#wool-s)', '#7d6646', 'M42 14 60 22 78 14 98 26 108 122 94 124 90 64V130H30V64L26 124 12 122 22 26Z',
          '<path d="M42 14 54 62 60 130M78 14 66 62 60 72M34 92h14M72 92h14"/><circle cx="66" cy="84" r="2" fill="#4a3c28"/><circle cx="66" cy="104" r="2" fill="#4a3c28"/>'),
 'jeans': ('url(#twill-s)', '#c9963f', 'M32 10H88L94 130H68L60 54 52 130H26Z',
           '<path d="M32 22H88M60 22V50Q60 54 56 56M38 22Q42 36 54 32M82 22Q78 36 66 32M48 22V14M72 22V14" stroke-dasharray="2 1.6"/><path d="M28 120H50M70 120H92" stroke-dasharray="2 1.6"/><circle cx="60" cy="16" r="1.8" fill="#c9963f"/>'),
 'djacket': ('url(#twill-l)', '#d9a24a', 'M40 18 60 26 80 18 104 32 100 104 88 102V116H32V102L20 104 16 32Z',
             '<path d="M40 18 52 30 60 26 68 30 80 18M60 26V116M32 104H88M38 44H54V58H38ZM66 44H82V58H66ZM38 50H54M66 50H82M46 36V44M74 36V44" stroke-dasharray="2 1.6"/><circle cx="60" cy="40" r="1.6" fill="#d9a24a"/><circle cx="60" cy="60" r="1.6" fill="#d9a24a"/><circle cx="60" cy="80" r="1.6" fill="#d9a24a"/>'),
 'sweater': ('url(#knit-s)', '#a8997c', 'M42 18Q60 32 78 18L104 30 102 112 88 112V126H32V112L18 112 16 30Z',
             '<path d="M45 21Q60 36 75 21M32 118H88M20 106H32M88 106H100" stroke-width="3" stroke="#c7b99c"/>'),
}

def garment(k):
    fill, st, out, det = GARMENTS[k]
    return (f'<svg viewBox="0 0 120 140" aria-hidden="true"><path d="{out}" fill="{fill}"/><path d="{out}" fill="url(#gshade)"/>'
            f'<g fill="none" stroke="{st}" stroke-width="1" stroke-linejoin="round" stroke-linecap="round">{det}</g>'
            f'<path d="{out}" fill="none" stroke="rgba(0,0,0,.35)" stroke-width=".8" stroke-linejoin="round"/></svg>')

PHOTOS = {'shirt': '1603252109303-2751441dd157', 'dress': '1623609163841-5e69d8c62cc7', 'coat': '1619603364904-c0498317e145',
          'jeans': '1602293589930-45aad59ba3ab', 'djacket': '1611312449408-fcece27cdbb7', 'sweater': '1601379327928-bedfaf9da2d0'}

def photo(k, alt):
    u = f'https://images.unsplash.com/photo-{PHOTOS[k]}?fit=crop&w=720&h=900&q=72&auto=format'
    return f'<img src="{u}" alt="{alt}" loading="lazy" decoding="async">'

def products(items):
    return '\n'.join(f'        <figure><div class="art photo">{photo(k, n)}</div><figcaption><b>{n}</b><span class="caps tr">{t}</span></figcaption></figure>' for k, n, t in items)

def faq(items):
    return '\n'.join(f'        <details><summary>{q}<i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in items)

def chk(items):
    return '\n'.join(f'            <li><em>0{i}</em><span>{t}</span></li>' for i, t in enumerate(items, 1))

MQ = ''.join(f'<span>{w} ·</span>' for w in ['Shirts', 'Blouses', 'Dresses', 'Outerwear', 'Jeans', 'Denim jackets', 'Skirts', 'Sweaters', 'Cardigans'])
from urllib.parse import quote

ADDR_KO = '경기도 광주시 초월읍 무갑길23번길 41'
ADDR_EN = '41, Mugap-gil 23beon-gil, Chowol-eup, Gwangju-si, Gyeonggi-do, Republic of Korea'

ko = dict(
    lang='ko', wb='keep-all', title='뉴데이트레이딩컴퍼니 — 의류 OEM·ODM 제조',
    desc='의류봉제공장, 데님공장, 니트(스웨터)공장을 운영하는 OEM·ODM 전문기업 ㈜뉴데이트레이딩컴퍼니',
    navlabel='주 메뉴', logolabel='뉴데이트레이딩 처음으로',
    m_plants='공장 소개', m_process='생산 흐름', m_market='거래 국가', m_quote='견적 문의',
    other='en.html', otherlang='en', othername='EN',
    h1='세 개의 자체 공장에서<br>직접 만듭니다.',
    lead='㈜뉴데이트레이딩컴퍼니는 의류봉제·데님·니트(스웨터) 공장을 운영하는 OEM·ODM 전문기업입니다. 소량부터 대량까지, 샘플부터 출고까지 한 담당자가 진행합니다.',
    cta='견적 문의',
    s1='설립 · Est.', s2='월 생산능력 (장)', s3='생산 인력 (명)', s4='거래 브랜드',
    k_plants='Factories · 공장 소개', h_plants='품목별로 전문 공장을<br>따로 운영합니다',
    p_plants='의류봉제, 데님, 니트(스웨터) 공장을 함께 운영해 한 브랜드의 여러 품목을 한곳에서 생산할 수 있습니다.',
    plants=plants([
        ('oxford', '의류봉제공장', '셔츠, 블라우스, 원피스, 아우터 같은 우븐·컷앤소 의류를 봉제합니다.', 'Woven · Cut &amp; sew'),
        ('twill', '데님공장', '청바지, 데님 재킷, 스커트 등 데님 의류를 봉제하고 가공합니다.', 'Denim pants · Outerwear'),
        ('knit', '니트(스웨터)공장', '스웨터, 가디건 등 니트웨어를 편직부터 마무리까지 생산합니다.', 'Sweaters · Cardigans'),
    ]),
    k_process='Process · 생산 흐름', h_process='샘플부터 출하까지<br>한 회사가 책임집니다',
    p_process='공정마다 업체를 따로 찾을 필요가 없습니다. 샘플 개발부터 양산, 검품, 출하까지 한 담당자와 소통하며 진행합니다.',
    steps=steps([('샘플 개발', '작업지시서·디자인 검토, 패턴, 샘플 제작'), ('원단·부자재', '원단과 부자재 준비, 입고 확인'), ('재단', '사이즈별 재단'),
                 ('봉제·편직', '봉제, 데님, 니트 공장별 생산'), ('마무리·가공', '가공, 다림질, 마무리'), ('검품·출하', '검품 후 포장, 출고')]),
    k_str='Why Newday · 강점', h_str='빠르고, 합리적이고,<br>말이 잘 통하는 공장',
    p_str='브랜드가 생산 파트너에게 가장 바라는 네 가지에 집중합니다.',
    strengths=strengths([('빠른 샘플과 생산', '샘플 제작과 양산 일정을 빠르게 진행해 시즌 출시에 맞춥니다.'), ('합리적인 생산가격', '직접 운영하는 공장에서 생산해 불필요한 중간 비용을 줄입니다.'),
                         ('대량·소량 모두 가능', '신생 브랜드의 소량 오더부터 대량 양산 오더까지 생산합니다.'), ('원활한 소통', '담당자가 샘플부터 출하까지 진행 상황을 바로바로 공유합니다.')]),
    k_market='Markets · 거래 국가', h_market='국내외 10여 개<br>브랜드와 거래합니다',
    p_market='한국, 중국, 미국, 호주의 브랜드에 의류를 생산·공급하고 있습니다.',
    countries=countries([('Korea', '한국'), ('China', '중국'), ('USA', '미국'), ('Australia', '호주')]),
    k_contact='Contact · 생산 문의',
    h_contact='작업지시서나 샘플 사진을 보내주시면 견적을 안내해 드립니다',
    p_contact='품목, 수량, 희망 납기를 알려주시면 생산 일정을 확인해 회신합니다. 공장 방문 상담도 가능합니다.',
    info=info([('주소', ADDR_KO), ('대표전화', '<a href="tel:16009593">1600-9593</a>'), ('이메일', '<a href="mailto:info@newdaytc.com">info@newdaytc.com</a>'),
               ('운영시간', '평일 10:00 ~ 16:00<br>점심시간 13:00 ~ 14:00')]),
    form=form([
        ('', '회사·브랜드명', '<input id="q-company" autocomplete="organization" placeholder="회사 또는 브랜드 이름">'),
        ('', '담당자', '<input id="q-name" autocomplete="name" placeholder="이름">'),
        ('', '이메일 또는 연락처', '<input id="q-phone" type="text" autocomplete="email" placeholder="name@brand.com">'),
        ('', '품목', '<select id="q-type">__TYPES__</select>'),
        ('', '원단·혼용률', '<input id="q-mat" placeholder="예: 면 100%">'),
        ('', '예상 수량', '<input id="q-qty" inputmode="numeric" placeholder="예: 1,000장">'),
        ('full', '희망 납기', '<input id="q-due" placeholder="예: 2027년 2월 말">'),
        ('full', '요청 사항', '<textarea id="q-msg" placeholder="사이즈 구성, 색상, 부자재 등을 적어주세요."></textarea>'),
    ], ['의류 봉제 (우븐·컷앤소)', '데님', '니트(스웨터)', '기타']),
    send='문의 보내기', totop='맨 위로',
    ch_open='상담 문의', ch_close='닫기', ch_title='무엇을 도와드릴까요?', ch_sub='남겨 주시면 담당자가 확인 후 연락드립니다.<br>평일 10:00–16:00',
    ch_company='회사·브랜드명 *', ch_name='담당자 *', ch_contact='이메일 또는 연락처', ch_msg='문의 내용', ch_send='보내기',
    ch_links='<a href="tel:16009593">전화 1600-9593</a><a href="mailto:info@newdaytc.com">이메일</a><a href="#contact">자세한 견적 문의</a>',
    f_name='㈜뉴데이트레이딩컴퍼니',
    f_info=f'대표 김성진 · 사업자등록번호 419-86-01283<br>{ADDR_KO}<br>대표전화 1600-9593 · info@newdaytc.com',
    f_h1='생산', f_l1=links([('#plants', '의류봉제공장'), ('#plants', '데님공장'), ('#plants', '니트(스웨터)공장')]),
    f_h2='고객', f_l2=links([('#strengths', '강점'), ('#faq', '자주 묻는 질문'), ('#contact', '생산 문의'), ('en.html', 'English')]),
    jslabels='{"need":"회사·브랜드명과 담당자 이름을 입력해 주세요.","subj":"[생산 문의]","sending":"보내는 중입니다… (최대 20초)","ok":"문의가 접수되었습니다. 확인 후 연락드리겠습니다.","rate":"잠시 후 다시 보내 주세요. 짧은 시간에 너무 많이 보냈습니다.","fail":"전송에 실패했습니다. 다음 주소로 직접 메일을 보내 주세요:","f":["회사·브랜드명","담당자","이메일·연락처","품목","원단·혼용률","예상 수량","희망 납기","요청 사항"]}',
)

en = dict(
    lang='en', wb='normal', title='Newday Trading Company — Apparel OEM / ODM',
    desc='Newday Trading Company is an OEM/ODM apparel manufacturer running garment sewing, denim and knit (sweater) factories in Korea.',
    navlabel='Main menu', logolabel='Newday Trading Company home',
    m_plants='Factories', m_process='Process', m_market='Markets', m_quote='Get a quote',
    other='index.html', otherlang='ko', othername='KR',
    h1='Made in our own<br>three factories.',
    lead='Newday Trading Company is an OEM/ODM apparel maker running sewing, denim and knitwear factories in Korea. One contact person takes your order from sample to shipment, for small runs and bulk alike.',
    cta='Request a quote',
    s1='Founded', s2='Pieces per month', s3='Production staff', s4='Brand partners',
    k_plants='Factories', h_plants='A dedicated factory<br>for each product type',
    p_plants='With sewing, denim and knit factories under one company, a brand can produce several product categories with a single partner.',
    plants=plants([
        ('oxford', 'Garment sewing factory', 'Woven and cut-and-sew apparel such as shirts, blouses, dresses and outerwear.', 'Woven · Cut &amp; sew'),
        ('twill', 'Denim factory', 'Sewing and finishing of denim apparel such as jeans, denim jackets and skirts.', 'Denim pants · Outerwear'),
        ('knit', 'Knit (sweater) factory', 'Sweaters, cardigans and other knitwear, from knitting to finishing.', 'Sweaters · Cardigans'),
    ]),
    k_process='Process', h_process='One partner from<br>sample to shipment',
    p_process="You don't need a separate vendor for each step. One contact person manages your order from sample development through production, inspection and shipping.",
    steps=steps([('Sampling', 'Tech pack review, pattern making and samples'), ('Fabric and trims', 'Sourcing and incoming checks'), ('Cutting', 'Cutting by size'),
                 ('Sewing and knitting', 'Production in our sewing, denim and knit factories'), ('Finishing', 'Processing, pressing and final touches'), ('Inspection and shipping', 'Quality inspection, packing and dispatch')]),
    k_str='Why Newday', h_str='Fast, fairly priced and<br>easy to work with',
    p_str='We focus on the four things brands need most from a manufacturing partner.',
    strengths=strengths([('Fast sampling and production', 'We move quickly on samples and bulk production so your products launch on time.'),
                         ('Competitive pricing', 'Production runs in factories we operate ourselves, which keeps extra costs out of your price.'),
                         ('Small and large orders', 'From small first orders for new brands to bulk production runs.'),
                         ('Clear communication', 'Your contact person shares progress at every stage, from sample to shipment.')]),
    k_market='Markets', h_market='Working with more than<br>10 brands worldwide',
    p_market='We manufacture and supply apparel for brands in Korea, China, the USA and Australia.',
    countries=countries([('Korea', 'Republic of Korea'), ('China', "People's Republic of China"), ('USA', 'United States'), ('Australia', 'Commonwealth of Australia')]),
    k_contact='Contact',
    h_contact='Send us your tech pack or sample photos for a quote',
    p_contact='Tell us the product, quantity and target delivery date, and we will check our production schedule and reply. Factory visits are welcome.',
    info=info([('Address', ADDR_EN), ('Email', '<a href="mailto:info@newdaytc.com">info@newdaytc.com</a>'),
               ('Phone', '1600-9593 (calls from within Korea)<br>Overseas customers, please contact us by email.'), ('Hours', 'Mon–Fri 10:00–16:00 KST<br>Lunch break 13:00–14:00')]),
    form=form([
        ('', 'Company or brand', '<input id="q-company" autocomplete="organization" placeholder="Company or brand name">'),
        ('', 'Contact name', '<input id="q-name" autocomplete="name" placeholder="Your name">'),
        ('', 'Email or phone', '<input id="q-phone" autocomplete="email" placeholder="you@company.com">'),
        ('', 'Product type', '<select id="q-type">__TYPES__</select>'),
        ('', 'Fabric and composition', '<input id="q-mat" placeholder="e.g. 100% cotton">'),
        ('', 'Estimated quantity', '<input id="q-qty" inputmode="numeric" placeholder="e.g. 1,000 pcs">'),
        ('full', 'Target delivery date', '<input id="q-due" placeholder="e.g. end of February 2027">'),
        ('full', 'Details', '<textarea id="q-msg" placeholder="Size range, colors, trims and other requirements"></textarea>'),
    ], ['Woven / cut-and-sew', 'Denim', 'Knit (sweater)', 'Other']),
    send='Send inquiry', totop='Back to top',
    ch_open='Contact us', ch_close='Close', ch_title='How can we help?', ch_sub='Leave a message and our team will get back to you.<br>Mon–Fri 10:00–16:00 KST',
    ch_company='Company or brand *', ch_name='Your name *', ch_contact='Email', ch_msg='Message', ch_send='Send',
    ch_links='<a href="mailto:info@newdaytc.com">info@newdaytc.com</a><a href="#contact">Detailed quote form</a>',
    f_name='Newday Trading Company Co., Ltd.',
    f_info=f'CEO Kim Sungjin · Business Registration No. 419-86-01283<br>{ADDR_EN}<br>info@newdaytc.com',
    f_h1='Factories', f_l1=links([('#plants', 'Garment sewing'), ('#plants', 'Denim'), ('#plants', 'Knit (sweater)')]),
    f_h2='Customers', f_l2=links([('#strengths', 'Why Newday'), ('#faq', 'FAQ'), ('#contact', 'Get a quote'), ('index.html', '한국어')]),
    jslabels='{"need":"Please enter your company or brand and your name.","subj":"[Production inquiry]","sending":"Sending… (up to 20 seconds)","ok":"Thank you. Your inquiry has been received and we will get back to you soon.","rate":"Too many requests in a short time. Please try again in a few minutes.","fail":"Sending failed. Please email us directly at","f":["Company or brand","Contact name","Email or phone","Product type","Fabric and composition","Estimated quantity","Target delivery date","Details"]}',
)

ko.update(
    url='https://newdaytc.com/', mq=MQ,
    man_h='좋은 옷은<br>좋은 공장에서 시작됩니다.',
    man_p='원단을 고르는 일부터 마지막 실밥을 정리하는 일까지, 브랜드가 그린 옷이 그대로 나오도록 우리 공장에서 직접 챙깁니다.',
    k_prod='Products · 생산 품목', h_prod='이런 옷을<br>만듭니다',
    p_prod='우븐, 데님, 니트 세 공장에서 상의부터 아우터, 데님, 니트웨어까지 생산합니다.',
    products=products([('shirt', '셔츠·블라우스', 'Woven'), ('dress', '원피스·스커트', 'Woven'), ('coat', '아우터', 'Woven · Cut &amp; sew'),
                       ('jeans', '청바지', 'Denim'), ('djacket', '데님 재킷', 'Denim'), ('sweater', '스웨터·가디건', 'Knit')]),
    k_faq=' · 자주 묻는 질문', h_faq='처음 문의하시는<br>분들이 자주 묻습니다',
    p_faq='더 궁금한 점은 문의 양식이나 이메일로 보내 주세요.',
    faq=faq([
        ('최소 주문 수량은 얼마인가요?', '품목, 원단, 공정에 따라 달라집니다. 작업지시서나 샘플 사진을 보내주시면 가능한 수량을 안내해 드립니다. 신생 브랜드의 소량 오더도 상담할 수 있습니다.'),
        ('샘플만 먼저 만들 수 있나요?', '네. 샘플 개발부터 시작해 확인을 거친 뒤 양산으로 넘어갑니다. 샘플 비용과 기간은 디자인에 따라 상담 후 안내합니다.'),
        ('디자인 단계부터 도움을 받을 수 있나요?', 'OEM과 ODM을 모두 진행합니다. 작업지시서와 디자인 검토, 패턴 작업부터 함께합니다.'),
        ('생산 기간은 얼마나 걸리나요?', '수량과 공정에 따라 다릅니다. 품목, 수량, 희망 납기를 알려주시면 생산 일정을 확인해 회신합니다.'),
        ('공장 방문이 가능한가요?', '네. 미리 연락 주시면 방문 상담을 진행합니다.'),
        ('해외 브랜드도 거래하나요?', '네. 한국과 함께 중국, 미국, 호주 브랜드와 거래하고 있습니다. 해외 고객은 이메일(info@newdaytc.com)로 문의해 주세요.'),
    ]),
    maps=f'<a href="https://map.naver.com/p/search/{quote(ADDR_KO)}" target="_blank" rel="noopener">네이버 지도</a><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(ADDR_KO)}" target="_blank" rel="noopener">Google 지도</a>',
    chk_h='견적에 필요한 내용',
    chk=chk(['작업지시서 또는 샘플 사진', '품목과 원단·혼용률', '수량과 사이즈 구성', '희망 납기']),
)

en.update(
    url='https://newdaytc.com/en.html', mq=MQ,
    man_h='Good clothes start<br>in a good factory.',
    man_p='From choosing fabric to trimming the last thread, we look after every step in our own factories, so the garment comes out the way you designed it.',
    k_prod='Products', h_prod='What we<br>make',
    p_prod='Across our woven, denim and knit factories we produce tops, outerwear, denim and knitwear.',
    products=products([('shirt', 'Shirts &amp; blouses', 'Woven'), ('dress', 'Dresses &amp; skirts', 'Woven'), ('coat', 'Outerwear', 'Woven · Cut &amp; sew'),
                       ('jeans', 'Jeans', 'Denim'), ('djacket', 'Denim jackets', 'Denim'), ('sweater', 'Sweaters &amp; cardigans', 'Knit')]),
    k_faq='', h_faq='Questions we<br>often hear',
    p_faq='Anything else? Send it through the form or by email.',
    faq=faq([
        ('What is your minimum order quantity?', 'It depends on the product, fabric and process. Send us a tech pack or sample photos and we will tell you what quantity works. Small first orders from new brands are welcome to ask.'),
        ('Can we start with a sample only?', 'Yes. We start with sample development and move to bulk production once you approve it. Sample cost and timing depend on the design and are quoted after we review it.'),
        ('Can you help from the design stage?', 'We work on both OEM and ODM projects, starting from tech pack and design review and pattern making.'),
        ('How long does production take?', 'It depends on quantity and process. Tell us the product, quantity and target delivery date and we will check our schedule and reply.'),
        ('Can we visit the factory?', 'Yes. Contact us in advance and we will arrange a visit.'),
        ('Do you work with overseas brands?', 'Yes. Besides Korea, we work with brands in China, the USA and Australia. Overseas customers, please contact us at info@newdaytc.com.'),
    ]),
    maps=f'<a href="https://www.google.com/maps/search/?api=1&amp;query={quote(ADDR_KO)}" target="_blank" rel="noopener">Google Maps</a>',
    chk_h='What to include',
    chk=chk(['Tech pack or sample photos', 'Product type and fabric composition', 'Quantity and size breakdown', 'Target delivery date']),
)

for name, d in (('index.html', ko), ('en.html', en)):
    html = PAGE.substitute(d)
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(html)
    print('ok', name, len(html))
