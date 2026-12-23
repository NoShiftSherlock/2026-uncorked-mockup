import pathlib
D=pathlib.Path(__file__).parent
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cormorant+Garamond:wght@600&family=Source+Sans+3:wght@400;600;700&family=Manrope:wght@400;600;700&display=swap">'
BANNER='<div class="mock">Mockup for team review, not live. Numbers are Jan 1 to Nov 6, 2026 and get replaced by the full-year rerun on Jan 1. Buttons are placeholders.</div>'
STATIC='''<section class="static" aria-label="2026, Uncorked in text">
<h2>2026, Uncorked: the year in review</h2>
<p class="sub">Orders across AccelPay brand stores, ReserveBar.com and Minibar in 2026.</p>
<div class="grid">
<div><h3>Bottles</h3><ul><li>Most-ordered bottle: Veuve Clicquot Yellow Label</li><li>Top seller: Don Julio 1942, FIFA World Cup Edition</li><li>Then Casa Dragones Cristalino, SirDavis American Whisky and Johnnie Walker Blue Label</li></ul></div>
<div><h3>Categories</h3><ul><li>Whiskey: 40% of sales</li><li>Tequila and mezcal: 20%</li><li>Champagne: 14%</li><li>Cognac and brandy: 6%, wine: 5%</li></ul></div>
<div><h3>Gifts</h3><ul><li>About 1 in 5 orders was a gift</li><li>Half of Champagne orders were gifts</li><li>Gift notes: 26% said thank you, 26% cheers, 19% birthday, 17% congrats</li></ul></div>
<div><h3>Timing</h3><ul><li>Busiest day: Thursday, January 29 (Veuve Clicquot Puffy edition drop)</li><li>Busiest hour: Friday at 4pm. Weekday afternoons carry the week</li><li>Father's Day beat Mother's Day by 12%</li></ul></div>
<div><h3>Places</h3><ul><li>New York: 25% of orders, then California 11% and Florida 8%</li><li>Top cities: New York, Brooklyn, Chicago, Miami, Washington, DC</li></ul></div>
<div><h3>Drinks and reading</h3><ul><li>Recipe of the year: Cointreau Original Margarita</li><li>Pre-sale of the year: Wild Turkey Austin Nichols Archives Gold Foil, 1,600+ bottles</li><li>Most-read story: the Drink Holidays Calendar</li></ul></div>
<div><h3>Brands</h3><ul><li>Nearly 100 brands had their first sales ever online with us in 2026</li><li>Fastest new store to $10K: 6 days. To $100K: 26 days</li></ul></div>
</div>
<p><button class="btn" type="button" data-restart>Play the story again</button></p>
</section>'''
STORY=lambda site:f'<div class="uc"><div class="wrap"><div class="top"><b style="letter-spacing:.12em;text-transform:uppercase;font-size:12px;color:#FF6A1F">2026, Uncorked</b><span>Tap or use arrow keys</span></div><div class="stage" id="uc-stage" data-site="{site}" data-tone="dark" aria-roledescription="story" aria-live="polite"></div>{STATIC}</div></div>'
def page(title,desc,css,body,depth='../'):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title}</title><meta name="description" content="{desc}">{FONTS}<link rel="stylesheet" href="{depth}assets/story.css"><style>{css}
.mock{{background:#121213;color:#EEEEEE;border-bottom:1px solid #2A2A2C;font:600 13px/1.4 "Plus Jakarta Sans",Arial,sans-serif;text-align:center;padding:8px 16px}}</style></head><body>{BANNER}{body}<script src="{depth}assets/story.js"></script></body></html>'''

AP_CSS='''body{margin:0;background:#fff;color:#120408;font-family:Manrope,Arial,sans-serif}
.apnav{display:flex;align-items:center;justify-content:space-between;max-width:1280px;margin:0 auto;padding:28px 40px}
.apnav nav{display:flex;gap:36px;align-items:center;font-weight:600;font-size:17px}
.apnav nav a{color:#120408;text-decoration:none}
.apnav .demo{background:#FB4B4E;color:#fff!important;border-radius:999px;padding:13px 26px}
.aphero{max-width:860px;margin:0 auto;padding:30px 24px 34px;text-align:center}
.aphero .crumb{font-size:13px;color:#71686B;margin-bottom:14px}
.aphero h1{font-size:56px;line-height:1.02;margin:0 0 14px;font-weight:700;letter-spacing:-.5px}
.aphero p{font-size:19px;color:#71686B;margin:0}
.apband{background:#0B0B0C;padding:40px 16px 56px}
.apcta{max-width:1120px;margin:56px auto;background:#120408;color:#fff;border-radius:24px;padding:48px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.apcta h2{font-size:36px;margin:0 0 8px}.apcta p{margin:0;color:#A09B9C}
.apcta a{background:#FB4B4E;color:#fff;text-decoration:none;font-weight:700;border-radius:999px;padding:15px 28px}
.apfoot{border-top:1px solid #EFF0EE;padding:36px 40px;max-width:1280px;margin:0 auto;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;color:#71686B;font-size:14px}
@media(max-width:900px){.apnav nav a:not(.demo){display:none}.apnav{padding:20px}.aphero h1{font-size:40px}.apcta{margin:32px 16px;padding:32px}}'''
AP_BODY=f'''<header class="apnav"><img src="../assets/accelpay-wordmark.svg" alt="AccelPay" height="32"><nav><a href="#">Solutions</a><a href="#">Resources</a><a href="#">For Retailers</a><a class="demo" href="#">Schedule demo</a></nav></header>
<section class="aphero"><div class="crumb">accelpay.io/2026-uncorked</div><h1>2026, Uncorked</h1><p>A year of online orders across AccelPay brand stores, ReserveBar.com and Minibar: what sold, what was gifted, and when people bought. Take the quiz, then use it to plan 2027.</p></section>
<div class="apband">{STORY("accelpay")}</div>
<section class="apcta"><div><h2>Plan your 2027 launches</h2><p>Grow online sales on your own site and on the ReserveBar and Minibar marketplaces.</p></div><a href="#">Schedule demo</a></section>
<footer class="apfoot"><span>© 2026 AccelPay. Part of Vesper Commerce.</span><span>Solutions · Resources · Blog · Pricing · Privacy</span></footer>'''

RB_CSS='''body{margin:0;background:#f7f5f3;color:#353535;font-family:"Source Sans 3",Arial,sans-serif}
.rbpromo{background:#353535;color:#fff;text-align:center;font-size:13px;letter-spacing:.04em;padding:9px}
.rbhead{background:#fff;border-bottom:1px solid #e6e1da}
.rbtop{max-width:1320px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;padding:18px 32px;gap:20px}
.rbsearch{flex:0 1 340px;border:1px solid #d9d3ca;border-radius:4px;padding:9px 12px;color:#999;font-size:14px}
.rbicons{display:flex;gap:22px;font-size:14px}
.rbmenu{max-width:1320px;margin:0 auto;display:flex;gap:30px;justify-content:center;padding:0 32px 14px;font-size:14px;letter-spacing:.06em;text-transform:uppercase;font-weight:600}
.rbmenu span:last-child{color:#b59048}
.rbhero{max-width:860px;margin:0 auto;padding:40px 24px 30px;text-align:center}
.rbhero .crumb{font-size:13px;color:#616161;margin-bottom:12px;letter-spacing:.04em}
.rbhero h1{font-family:"Cormorant Garamond",Georgia,serif;font-size:60px;line-height:1;font-weight:600;margin:0 0 12px}
.rbhero p{font-size:18px;color:#616161;margin:0}
.rbband{background:#0B0B0C;padding:40px 16px 56px}
.rbshop{max-width:1180px;margin:0 auto 60px;padding:0 24px}
.rbshop h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:38px;font-weight:600;text-align:center;margin:0 0 22px}
.rbgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px}
.rbcard{background:#fff;border-radius:8px;padding:18px;display:grid;gap:8px;text-align:center}
.rbcard .img{height:180px;border-radius:6px;background:linear-gradient(160deg,#ECE6DC,#D9C7A3);display:flex;align-items:center;justify-content:center;color:#6E675F;font-size:12px}
.rbcard b{font-size:15px}.rbcard a{color:#b59048;font-weight:700;text-decoration:none;font-size:14px}
.rbbrands{background:#353535;color:#fff;text-align:center;padding:50px 24px}
.rbbrands h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:36px;font-weight:600;margin:0 0 8px}
.rbbrands p{color:#cfc8bd;margin:0 0 18px}
.rbbrands a{display:inline-block;background:#b59048;color:#1E1B17;font-weight:700;text-decoration:none;padding:13px 26px;border-radius:4px}
.rbfoot{padding:32px;text-align:center;font-size:13px;color:#616161}
@media(max-width:900px){.rbsearch,.rbmenu{display:none}.rbhero h1{font-size:44px}}'''
CARDS=''.join(f'<div class="rbcard"><div class="img">product image</div><b>{n}</b><span class="sub">{s}</span><a href="#">Shop now</a></div>' for n,s in [("Veuve Clicquot Yellow Label","Most-ordered bottle of 2026"),("Don Julio 1942","Top seller of the year"),("Casa Dragones Cristalino","Top 5 of 2026"),("Johnnie Walker Blue Label","The classic gift bottle")])
RB_BODY=f'''<div class="rbpromo">Same-day delivery and nationwide shipping</div>
<header class="rbhead"><div class="rbtop"><img src="../assets/reservebar-logo.svg" alt="ReserveBar" width="145" height="20"><div class="rbsearch">Search spirits, wine and gifts</div><div class="rbicons"><span>Account</span><span>Cart</span></div></div>
<div class="rbmenu"><span>Spirits</span><span>Wine</span><span>Champagne</span><span>Gifts</span><span>Personalization</span><span>Corporate</span><span>2026, Uncorked</span></div></header>
<section class="rbhero"><div class="crumb">reservebar.com/experiences/2026-uncorked</div><h1>2026, Uncorked</h1><p>The bottles, the gifts, the busiest days and the notes people sent with them. Here's how 2026 poured out on ReserveBar and Minibar.</p></section>
<div class="rbband">{STORY("reservebar")}</div>
<section class="rbshop" id="shop"><h2>Shop the 2026 favorites</h2><div class="rbgrid">{CARDS}</div></section>
<section class="rbbrands" id="brands"><h2>Sell your brand on ReserveBar</h2><p>List on ReserveBar.com and the Minibar Delivery app, or add our checkout to your own site. 3,500+ licensed retail stores shipping to 40+ states.</p><a href="#">Work with ReserveBar</a></section>
<footer class="rbfoot">Please enjoy responsibly. You must be 21 or older to purchase alcohol. © 2026 ReserveBar</footer>'''

IDX_CSS='''body{margin:0;background:#0B0B0C;color:#EEEEEE;font-family:"Plus Jakarta Sans",Arial,sans-serif}
main{max-width:880px;margin:0 auto;padding:48px 24px;display:grid;gap:22px}
h1{font-size:56px;font-weight:700;letter-spacing:-.03em;color:#fff;margin:0;line-height:1}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.card{background:#121213;border:1px solid #2A2A2C;border-radius:18px;padding:24px;display:grid;gap:10px;text-decoration:none;color:inherit}
.card b{font-size:20px;color:#fff}.card span{color:#999}.card em{color:#FF6A1F;font-style:normal;font-weight:700}
ul{margin:0;padding-left:20px;display:grid;gap:6px}'''
IDX_BODY='''<main><div style="font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#FF6A1F">Page mockups for team review</div><h1>2026, Uncorked</h1>
<p>How the year-in-review story will look on each site at launch, the week of January 4. Tap through the story on either page; it works the same on phone and desktop.</p>
<div class="cards"><a class="card" href="accelpay/"><b>accelpay.io/2026-uncorked</b><span>For brands. Ends with "Plan your 2027 launches" and the holiday report.</span><em>Open mockup</em></a>
<a class="card" href="reservebar/"><b>reservebar.com/experiences/2026-uncorked</b><span>For shoppers and brands. Ends with "Shop the 2026 favorites" and "Sell your brand on ReserveBar".</span><em>Open mockup</em></a></div>
<div><b>What changes before launch</b><ul><li>Every number is replaced by the full-year rerun (Jan 1 to Dec 31, 2026) on Jan 1.</li><li>The gift notes, the 55.5M email figure and the named pre-sale brands are still waiting on approval.</li><li>Product cards and buttons will link to the real pages.</li><li>The text version under each story stays, so search engines and screen readers can read the stats.</li></ul></div></main>'''

(D/'index.html').write_text(page('2026, Uncorked: page mockups','Mockups for team review','\n'+IDX_CSS,IDX_BODY,depth=''))
(D/'accelpay/index.html').write_text(page('2026, Uncorked | AccelPay','A year of online alcohol orders: what sold, what was gifted, and when people bought.',AP_CSS,AP_BODY))
(D/'reservebar/index.html').write_text(page('2026, Uncorked | ReserveBar','How 2026 poured out on ReserveBar and Minibar.',RB_CSS,RB_BODY))
print('ok')
