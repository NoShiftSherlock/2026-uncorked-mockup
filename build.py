import pathlib
D=pathlib.Path(__file__).parent
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cormorant+Garamond:wght@600&family=Cormorant:ital,wght@0,500;0,600;0,700;1,500&family=Source+Sans+3:wght@400;600;700&family=Manrope:wght@400;600;700&display=swap">'
BANNER='<div class="mock">Mockup for team review, not live. Numbers are full-year 2026 (Jan 1 to Dec 31), except email and text counts, which run through Nov 6. Buttons are placeholders.</div>'
STATIC='''<section class="static" aria-label="2026, Uncorked in text">
<h2>2026, Uncorked: the year in review</h2>
<p class="sub">Orders on ReserveBar.com, Minibar and brand stores run by ReserveBar in 2026. The new brand store stats are from AccelPay.</p>
<div class="grid">
<div><h3>Bottles</h3><ul><li>Most-ordered bottle: Veuve Clicquot Yellow Label</li><li>Top seller by sales: also Veuve Clicquot Yellow Label</li><li>Then Don Julio 1942 FIFA World Cup Edition, The Macallan Sherry Oak 18 2026 Release, Johnnie Walker Blue Label and SirDavis American Whisky</li></ul></div>
<div><h3>Categories</h3><ul><li>Whiskey: 46% of sales</li><li>Tequila and mezcal: 19%</li><li>Champagne and sparkling: 13%</li><li>Cognac and brandy: 5%, wine: 5%</li></ul></div>
<div><h3>Gifts</h3><ul><li>About 1 in 4 orders was a gift</li><li>Half of Champagne orders were gifts</li><li>Gift notes: 28% said thank you, 25% cheers, 23% mentioned the holidays, 14% birthday</li></ul></div>
<div><h3>Timing</h3><ul><li>Busiest day: Thursday, December 10 (Smirnoff Ice Holiday Box drop)</li><li>Busiest hour: Friday at 4pm. Weekday afternoons carry the week</li><li>Father's Day beat Mother's Day by 10%</li></ul></div>
<div><h3>Places</h3><ul><li>New York: 20% of orders, then California 12% and Florida 8%</li><li>Top cities: New York, Brooklyn, Chicago, Los Angeles, Miami</li></ul></div>
<div><h3>Drinks and reading</h3><ul><li>Recipe of the year: Cointreau Original Margarita</li><li>Pre-sale of the year: Wild Turkey Austin Nichols Archives Gold Foil, 1,600+ bottles</li><li>Most-read story: the Drink Holidays Calendar</li></ul></div>
<div><h3>Brands</h3><ul><li>Nearly 100 brands had their first sales ever online with us in 2026</li><li>Fastest new store to $10K: 6 days. To $100K: 26 days</li></ul></div>
</div>
<p><button class="btn" type="button" data-restart>Play the story again</button></p>
</section>'''
STORY=lambda site:f'<div class="uc"><div class="wrap"><div class="top"><b style="letter-spacing:.12em;text-transform:uppercase;font-size:12px;color:#FF6A1F">2026, Uncorked</b><span>Tap or use arrow keys</span></div><div class="stage" id="uc-stage" data-site="{site}" data-tone="dark" aria-roledescription="story" aria-live="polite"></div>{STATIC}</div></div>'
def page(title,desc,css,body,depth='../',sheet='story.css'):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title}</title><meta name="description" content="{desc}">{FONTS}<link rel="stylesheet" href="{depth}assets/{sheet}"><style>{css}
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

RB_CSS='''body{margin:0;background:#fff;color:#212121;font-family:"Source Sans 3",Arial,sans-serif}
.mock{background:#353535!important;color:#F7F5F3!important;border-color:#353535!important;font-family:"Source Sans 3",Arial,sans-serif!important}
.rbpromo{background:#353535;color:#fff;text-align:center;font-size:13px;letter-spacing:.04em;padding:9px}
.rbhead{background:#fff;border-bottom:1px solid #eae5dd}
.rbtop{max-width:1320px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;padding:18px 32px;gap:20px}
.rbsearch{flex:0 1 340px;border:1px solid #d9d3ca;border-radius:4px;padding:9px 12px;color:#999;font-size:14px}
.rbicons{display:flex;gap:22px;font-size:14px}
.rbmenu{max-width:1320px;margin:0 auto;display:flex;gap:30px;justify-content:center;padding:0 32px 14px;font-size:14px;letter-spacing:.06em;text-transform:uppercase;font-weight:600}
.art{max-width:880px;margin:0 auto;padding:36px 24px 20px}
.crumb{font-size:13px;color:#616161;letter-spacing:.04em;margin-bottom:18px}.crumb b{color:#B59048;font-weight:600}
.art h1{font-family:Cormorant,"Cormorant Garamond",Georgia,serif;font-size:58px;line-height:1.02;font-weight:600;margin:0 0 14px;font-variant-numeric:lining-nums}
.art .dek{font-size:19px;color:#616161;margin:0 0 10px;line-height:1.5}
.art .meta{font-size:13px;color:#616161;margin-bottom:30px}
.art h2.sec{font-family:Cormorant,"Cormorant Garamond",Georgia,serif;font-size:38px;font-weight:600;margin:54px 0 10px;line-height:1.08}
.art p.body{font-size:18px;line-height:1.6;margin:0 0 22px;color:#353535}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin:8px 0 10px}
.note{font-size:13px;color:#616161;border-left:3px solid #B59048;padding:6px 12px;margin:10px 0 0;background:#F7F5F3}
.rbbrands{background:#F7F5F3;text-align:center;padding:54px 24px;margin-top:60px}
.rbbrands h2{font-family:Cormorant,"Cormorant Garamond",Georgia,serif;font-size:38px;font-weight:600;margin:0 0 8px}
.rbbrands p{color:#616161;margin:0 auto 20px;max-width:620px;font-size:17px}
.rbbrands a{display:inline-block;background:#B59048;color:#fff;font-weight:700;text-decoration:none;padding:13px 28px;border-radius:4px;letter-spacing:.04em;text-transform:uppercase;font-size:14px}
.rbfoot{padding:32px;text-align:center;font-size:13px;color:#616161;background:#353535;color:#cfc8bd}
@media(max-width:900px){.rbsearch,.rbmenu{display:none}.art h1{font-size:42px}.art h2.sec{font-size:31px}}'''
def slots(*ns): return '<div class="pair">'+''.join(f'<div class="slot" data-screen="{n}"></div>' for n in ns)+'</div>'
RB_BODY=f'''<div class="rbpromo">Same-day delivery and nationwide shipping</div>
<header class="rbhead"><div class="rbtop"><img src="../assets/reservebar-logo.svg" alt="ReserveBar" width="145" height="20"><div class="rbsearch">Search spirits, wine and gifts</div><div class="rbicons"><span>Account</span><span>Cart</span></div></div>
<div class="rbmenu"><span>Spirits</span><span>Wine</span><span>Champagne</span><span>Gifts</span><span>Personalization</span><span>Corporate</span></div></header>
<main class="uc"><article class="art">
<div class="crumb">Home / Blogs / <b>Industry Insights</b> &nbsp;·&nbsp; reservebar.com/blogs/industry-insights/2026-uncorked</div>
<h1>2026, Uncorked: the year in review</h1>
<p class="dek">We looked back at a year of orders across ReserveBar.com, Minibar and the brand stores we run with AccelPay. Here's what sold, what was gifted, when people ordered, and what brands can plan around in 2027.</p>
<div class="meta">Industry Insights · January 2027</div>
{slots(0)}
<h2 class="sec">The bottles of 2026</h2>
<p class="body">Veuve Clicquot Yellow Label showed up in more orders than any other bottle and brought in the most sales. Don Julio 1942's FIFA World Cup Edition came second by sales.</p>
{slots(1,2)}
<h2 class="sec">Whiskey led, tequila came second</h2>
<p class="body">Whiskey was 46% of sales. Tequila and mezcal were 19%, and Champagne and other sparkling wine 13%.</p>
{slots(3)}
<h2 class="sec">Gifting drove Champagne</h2>
<p class="body">About 1 in 4 orders went out as a gift. For Champagne it was half. And people wrote some great notes.</p>
{slots(4,5)}{slots(6,7)}
<h2 class="sec">When people ordered</h2>
<p class="body">The two weeks before Father's Day beat the two weeks before Mother's Day by 10%. The busiest day of the year was Thursday, December 10, when the Smirnoff Ice Holiday Box dropped. Weekday afternoons carried the week, and Friday at 4pm was the busiest hour.</p>
{slots(8,9)}{slots(10)}
<h2 class="sec">Where it shipped</h2>
<p class="body">New York ordered the most by a wide margin, followed by California and Florida.</p>
{slots(11)}
<h2 class="sec">Pre-sales and new brand stores</h2>
<p class="body">Pre-sales worked online. Wild Turkey Austin Nichols Archives Gold Foil had 1,600+ bottles claimed before release, and Woodford Reserve's 2026 Kentucky Derby bottle and The Macallan Time : Space drew big pre-sales too. And nearly 100 brands had their first sales ever online with us.</p>
{slots(12,13)}
<h2 class="sec">Getting the word out</h2>
<p class="body">For brands promoted to ReserveBar shoppers, a text earned 3.3 times what an email did.</p>
{slots(14,15)}
<h2 class="sec">What people mixed and read</h2>
<p class="body">The Margarita was the recipe of the year, and three Espresso Martinis made the top ten.</p>
{slots(16,17)}{slots(18)}
<p class="note">In Sanity each story screen above is an image (section image + alt text with the stat), since the CMS can't run the interactive. The same story runs interactive on accelpay.io/2026-uncorked.</p>
</article>
<section class="rbbrands" id="brands"><h2>Sell your brand on ReserveBar</h2><p>List on ReserveBar.com and the Minibar Delivery app, or add our checkout to your own site. 3,500+ licensed retail stores shipping to 40+ states.</p><a href="#">Partner with us</a></section>
<div class="stage" id="uc-stage" data-site="reservebar" data-mode="static" hidden></div>
</main>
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
<a class="card" href="reservebar/"><b>reservebar.com/blogs/industry-insights/2026-uncorked</b><span>For brands. An Industry Insights article in ReserveBar fonts and colors, with the story screens as images. Not linked from the homepage, gold bar or nav.</span><em>Open mockup</em></a></div>
<div><b>What changes before launch</b><ul><li>Numbers were updated to the full year on Jan 1. Email and text counts still need a refresh (currently through Nov 6).</li><li>Kate and Shehryar signed off on the stats 12/29. Top states shows the top 3 only.</li><li>Buttons will link to the real pages.</li><li>The text version under each story stays, so search engines and screen readers can read the stats.</li></ul></div></main>'''

(D/'index.html').write_text(page('2026, Uncorked: page mockups','Mockups for team review','\n'+IDX_CSS,IDX_BODY,depth=''))
(D/'accelpay/index.html').write_text(page('2026, Uncorked | AccelPay','A year of online alcohol orders: what sold, what was gifted, and when people bought.',AP_CSS,AP_BODY))
(D/'reservebar/index.html').write_text(page('2026, Uncorked: the year in review | ReserveBar Industry Insights','What sold, what was gifted and when people ordered on ReserveBar and Minibar in 2026.',RB_CSS,RB_BODY,sheet='story-rb.css'))
print('ok')
