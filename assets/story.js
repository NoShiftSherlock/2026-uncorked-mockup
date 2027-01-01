// 2026, Uncorked: builds the tap-through story into #uc-stage. The last screen changes by site (data-site="accelpay" or "reservebar").
(function(){
  var root=document.getElementById('uc-stage'); if(!root) return;
  var site=root.getAttribute('data-site'), RB=site==='reservebar', MODE=root.getAttribute('data-mode');
  var SRC=RB?'ReserveBar, Minibar and AccelPay orders, 2026.':'AccelPay, ReserveBar and Minibar orders, 2026.';

  var endScreen = site==='reservebar'
    ? '<section class="s dark" data-tone="dark"><div class="eyebrow">Thank you</div><h2>Here\'s to 2027.</h2>'+
      '<p class="sub" style="font-size:18px">Thanks to every brand that sold with us this year. Let\'s plan your launches, gifting moments and drops on ReserveBar.</p>'+
      '<div class="ctas push"><a class="cta" href="#brands">Sell your brand on ReserveBar</a><button class="cta ghost" type="button" data-share>Share this</button></div>'+
      '<p class="fine">Please enjoy responsibly. You must be 21 or older to purchase alcohol.</p></section>'
    : '<section class="s dark" data-tone="dark"><div class="eyebrow">Thank you</div><h2>Here\'s to 2027.</h2>'+
      '<p class="sub" style="font-size:18px">Thanks for being part of the year. Let\'s plan the launches, gifting moments and drops that come next.</p>'+
      '<div class="ctas push"><a class="cta" href="#schedule-demo">Plan your 2027 launches</a><a class="cta ghost" href="#holiday-report">Get the 2026 holiday report</a><button class="cta ghost" type="button" data-share>Share this</button></div>'+
      '<p class="fine">Please enjoy responsibly. 21+ only.</p></section>';

  root.innerHTML =
  '<div class="bars"></div>'+
  '<section class="s dark" data-tone="dark"><div class="eyebrow">'+(RB?'ReserveBar · Minibar · AccelPay':'AccelPay · ReserveBar · Minibar')+'</div><h1>2026, Uncorked</h1>'+
    '<p class="sub" style="font-size:19px">Here\'s how the year poured out. The bottles, the gifts, the busiest days and the notes people sent with them.</p>'+
    '<p class="push sub">Tap to start</p><p class="src">'+SRC+'</p></section>'+

  '<section class="s cream guess" data-tone="light"><div class="eyebrow">Your guess</div><h2>What was the most-ordered bottle of 2026?</h2><div class="opts">'+
    '<button class="opt" type="button">Tito\'s Handmade Vodka</button><button class="opt" type="button" data-right>Veuve Clicquot Yellow Label</button>'+
    '<button class="opt" type="button">Don Julio 1942</button><button class="opt" type="button">Buffalo Trace Bourbon</button></div>'+
    '<div class="answer"><div class="k">Veuve Clicquot</div><p class="sub">Yellow Label showed up in more orders than any other bottle, and it brought in the most sales too.</p></div></section>'+

  '<section class="s paper" data-tone="light"><div class="eyebrow">Top sellers</div><h2>The bottles that brought in the most</h2><ol class="rank">'+
    '<li><span class="n">1</span><span><b>Veuve Clicquot Yellow Label</b><small>The most-ordered bottle, too</small></span></li>'+
    '<li><span class="n">2</span><span><b>Don Julio 1942, FIFA World Cup Edition</b><small>The World Cup limited edition</small></span></li>'+
    '<li><span class="n">3</span><span><b>The Macallan Sherry Oak 18, 2026 Release</b><small>The top whisky of the year</small></span></li>'+
    '<li><span class="n">4</span><span><b>Johnnie Walker Blue Label</b><small>The classic gift bottle</small></span></li>'+
    '<li><span class="n">5</span><span><b>SirDavis American Whisky</b><small>The top American whisky</small></span></li></ol>'+
    '<p class="src">Ranked by ReserveBar and Minibar sales, 2026, including brand stores run by ReserveBar. Pre-orders, bulk orders, accessories and water excluded.</p></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">Category of the year</div><div class="big">46%</div><h2>of sales were whiskey. Tequila came second.</h2><div class="hbars">'+
    '<div class="hb"><span>Whiskey</span><span class="t"><i style="width:100%"></i></span><span class="v">46%</span></div>'+
    '<div class="hb"><span>Tequila, mezcal</span><span class="t"><i style="width:41.2%"></i></span><span class="v">19%</span></div>'+
    '<div class="hb"><span>Champagne</span><span class="t"><i style="width:28.7%"></i></span><span class="v">13%</span></div>'+
    '<div class="hb"><span>Cognac, brandy</span><span class="t"><i class="soft" style="width:11.2%"></i></span><span class="v">5%</span></div>'+
    '<div class="hb"><span>Wine</span><span class="t"><i class="soft" style="width:10.6%"></i></span><span class="v">5%</span></div></div>'+
    '<p class="src">Share of 2026 alcohol sales on ReserveBar, Minibar and brand stores run by ReserveBar. Whiskey includes bourbon, rye and Scotch. Champagne includes other sparkling wine.</p></section>'+

  '<section class="s gold guess" data-tone="gold"><div class="eyebrow">Your guess</div><h2>How many Champagne orders were sent as a gift?</h2><div class="opts">'+
    '<button class="opt" type="button">1 in 10</button><button class="opt" type="button">1 in 4</button><button class="opt" type="button" data-right>1 in 2</button></div>'+
    '<div class="answer"><div class="k">Half of them.</div><p class="sub">Champagne was the most-gifted category of the year. Across everything, about 1 in 4 orders was a gift.</p></div></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">What people wrote</div><h2>The gift notes of 2026</h2><div class="duo">'+
    '<div class="tile"><div class="k">28%</div><p>said thank you</p></div><div class="tile"><div class="k">25%</div><p>said cheers</p></div>'+
    '<div class="tile"><div class="k">23%</div><p>mentioned the holidays</p></div><div class="tile"><div class="k">14%</div><p>were for a birthday</p></div></div>'+
    '<p class="sub">And some of them were very funny.</p><p class="src">Share of gift messages using each word. A note can count twice.</p></section>'+

  '<section class="s cream" data-tone="light"><div class="eyebrow">Real gift notes, names removed</div><div class="quotes">'+
    '<div class="q">\u201cYou deserve this tequila. Not because you made good decisions, but because you survived the bad ones.\u201d</div>'+
    '<div class="q">\u201cI don\'t think I can legally pay for your therapy.\u201d</div>'+
    '<div class="q">\u201cSip responsibly. Text me irresponsibly.\u201d</div>'+
    '<div class="q">\u201cPer our agreement, here is our first installment payment.\u201d</div></div></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">Real gift notes, names removed</div><div class="quotes">'+
    '<div class="q">\u201cSorry I missed your birthday, had too much bourbon. Hope you enjoy!\u201d</div>'+
    '<div class="q">\u201cHappy 60th, Dad. You may be old, but so is the whiskey.\u201d</div>'+
    '<div class="q">\u201cSorry I quit! Hope this helps.\u201d</div>'+
    '<div class="q">\u201cThank you for all your hard work on my behalf. I hope we don\'t have to work together in the future!\u201d</div></div></section>'+

  '<section class="s paper guess" data-tone="light"><div class="eyebrow">Your guess</div><h2>Which brought in more orders?</h2><div class="opts">'+
    '<button class="opt" type="button">The two weeks before Mother\'s Day</button><button class="opt" type="button" data-right>The two weeks before Father\'s Day</button></div>'+
    '<div class="answer"><div class="k">Father\'s Day, by 10%.</div><p class="sub">Dad came out ahead. Mom\'s gifts leaned a little more toward Champagne.</p></div></section>'+

  '<section class="s gold" data-tone="gold"><div class="eyebrow">Busiest day of the year</div><h2>Thursday, December 10</h2>'+
    '<p class="sub" style="font-size:18px">The day the Smirnoff Ice Holiday Box dropped. Most of its orders came in between 5pm and 8pm, in the middle of the holiday gifting rush.</p>'+
    '<div class="duo push"><div class="tile"><div class="k">Fri</div><p>busiest day of the week, with Thursday right behind</p></div><div class="tile"><div class="k">Sun</div><p>quietest day of the week</p></div></div>'+
    '<p class="src">ReserveBar and Minibar orders, 2026, including brand stores run by ReserveBar. Day-of-week pattern leaves out the Dec 10 drop and corporate orders.</p></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">When people order</div><h2>Afternoons, all week. Friday at 4pm most of all.</h2>'+
    '<div class="heat" role="img" aria-label="Orders by day of week and hour. Busiest from 11am to 6pm on weekdays, peaking Friday at 4pm. Quietest overnight."></div>'+
    '<p class="sub">Shoppers order from their desks. Weekday afternoons from noon to 6pm carry the week.</p><p class="src">Relative ReserveBar and Minibar order volume by day and hour, 2026, Eastern time. Leaves out the Dec 10 drop and corporate orders.</p></section>'+

  '<section class="s paper" data-tone="light"><div class="eyebrow">Where it went</div><h2>New York ordered the most. By a lot.</h2><div class="hbars">'+
    '<div class="hb"><span>New York</span><span class="t"><i style="width:100%"></i></span><span class="v">20%</span></div>'+
    '<div class="hb"><span>California</span><span class="t"><i style="width:60.5%"></i></span><span class="v">12%</span></div>'+
    '<div class="hb"><span>Florida</span><span class="t"><i style="width:42.6%"></i></span><span class="v">8%</span></div></div>'+
    '<p class="sub">Top cities: New York, Brooklyn, Chicago, Los Angeles and Miami.</p><p class="src">Share of ReserveBar and Minibar orders by ship-to state, including brand stores run by ReserveBar.</p></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">Pre-sale of the year</div><h2>Wild Turkey Austin Nichols Archives Gold Foil</h2><div class="big">1,600+</div>'+
    '<p class="sub">bottles claimed before release. Woodford Reserve\'s 2026 Kentucky Derby bottle and The Macallan Time : Space Sherry Cask drew big pre-sales too.</p><p class="src">Pre-order bottles, 2026.</p></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">Brand stores, built with AccelPay</div><div class="eyebrow" style="color:'+(RB?'#F7F5F3':'#FFFFFF')+';letter-spacing:.08em;font-size:15px">Nearly</div><div class="big" style="margin-top:-10px">100</div><h2>brands had their first sales ever online with us in 2026.</h2><div class="duo">'+
    '<div class="tile"><div class="k">6 days</div><p>from first order to $10K, the fastest of the year</p></div><div class="tile"><div class="k">26 days</div><p>from first order to $100K</p></div></div>'+
    '<p class="src">AccelPay brand stores. Days counted from each brand\'s first order.</p></section>'+

  '<section class="s paper" data-tone="light"><div class="eyebrow">Getting the word out</div><div class="big">66.6M</div><h2>emails delivered to ReserveBar shoppers.</h2>'+
    '<p class="sub">Plus about 3.5 million texts. For brands, a text earned 3.3 times what an email did.</p><p class="src">ReserveBar email and text campaigns, Jan 1 to Dec 31, 2026.</p></section>'+

  '<section class="s dark" data-tone="dark"><div class="eyebrow">On social</div><div class="big">16.6M</div><h2>impressions. These were the posts people stopped for.</h2><ol class="rank tight">'+
    '<li><span class="n">1</span><span><b>Gentleman\'s Cut release</b> <small>January</small></span></li>'+
    '<li><span class="n">2</span><span><b>Gray Whale, Taste of the Coast</b> <small>May</small></span></li>'+
    '<li><span class="n">3</span><span><b>Edmond\'s Honor Bourbon release</b> <small>May</small></span></li>'+
    '<li><span class="n">4</span><span><b>Spooky cocktails with Crystal Head</b> <small>October</small></span></li>'+
    '<li><span class="n">5</span><span><b>Rare Character Single Barrel Rye</b> <small>April</small></span></li>'+
    '<li><span class="n">6</span><span><b>Dohba Mezcal collab post</b> <small>September</small></span></li>'+
    '<li><span class="n">7</span><span><b>Barrell Craft Spirits Foundation Single Barrel</b> <small>February</small></span></li>'+
    '<li><span class="n">8</span><span><b>Rare Character Single Barrel Bourbon</b> <small>March</small></span></li></ol>'+
    '<p class="src">ReserveBar social, 2026.</p></section>'+

  '<section class="s gold guess" data-tone="gold"><div class="eyebrow">Your guess</div><h2>Which cocktail was the recipe of the year?</h2><div class="opts">'+
    '<button class="opt" type="button">Espresso Martini</button><button class="opt" type="button">Aperol Spritz</button><button class="opt" type="button" data-right>Margarita</button><button class="opt" type="button">Mojito</button></div>'+
    '<div class="answer"><div class="k">The Margarita.</div><p class="sub">Cointreau\'s Original Margarita topped the list. Espresso Martinis showed up three times in the top ten.</p></div></section>'+

  '<section class="s cream" data-tone="light"><div class="eyebrow">Top cocktails</div><h2>The ten recipes of 2026</h2><ol class="rank tight">'+
    ['Cointreau Original Margarita','Grand Marnier Grand Old Fashioned','Ramazzotti Rosato Spritz','Mr Black Espresso Martini','Aperol Spritz','Van Gogh Double Espresso Martini','Bacardi Lime Mojito','Tanqueray Orange Blossom Fizz','Mozart Chocolate Espresso Martini','St-Germain Hugo Spritz']
      .map(function(t,k){return '<li><span class="n">'+(k+1)+'</span><span><b>'+t+'</b></span></li>'}).join('')+
    '</ol><p class="sub">Three spritzes and three Espresso Martinis made the list.</p><p class="src">Most-viewed cocktail recipes, 2026.</p></section>'+

  '<section class="s paper" data-tone="light"><div class="eyebrow">Most-read stories</div><h2>What people read between pours</h2><ol class="rank tight">'+
    ['Drink Holidays Calendar','Five Cocktails that Use Eggs','Irish Classic Cocktails','15 Trivia Facts About Spirits','Understanding Wine Ratings','The Complete Compendium of Celebrity Tequila','The Negroni Family Tree','Behind the Brand: Dan Aykroyd','Smoked Cocktails: Why and How to Make Them','The Making of Woodford Reserve Double Oaked Private Selections']
      .map(function(t,k){return '<li><span class="n">'+(k+1)+'</span><span><b>'+t+'</b></span></li>'}).join('')+
    '</ol><p class="src">Most-read articles, 2026.</p></section>'+

  endScreen+
  '<div class="hint">Tap right for next, left for back</div>';

  // day-by-hour grid (Mon..Sun x 0..23 ET, relative)
  var H=[[0.12,0.07,0.05,0.04,0.03,0.04,0.09,0.15,0.32,0.54,0.7,0.75,0.77,0.83,0.79,0.76,0.84,0.87,0.8,0.7,0.58,0.48,0.33,0.23],[0.13,0.1,0.05,0.04,0.06,0.07,0.11,0.18,0.31,0.57,0.65,0.71,0.8,0.84,0.83,0.79,0.83,0.78,0.8,0.65,0.56,0.44,0.35,0.23],[0.14,0.07,0.06,0.05,0.04,0.07,0.11,0.21,0.35,0.56,0.66,0.77,0.78,0.92,0.72,0.78,0.87,0.9,0.8,0.72,0.57,0.44,0.33,0.25],[0.18,0.12,0.07,0.04,0.04,0.05,0.12,0.2,0.4,0.48,0.68,0.74,0.8,0.89,0.84,0.89,0.86,0.83,0.8,0.67,0.58,0.47,0.39,0.31],[0.18,0.1,0.08,0.07,0.05,0.05,0.12,0.21,0.42,0.51,0.66,0.8,0.92,0.83,0.89,0.94,1.0,0.94,0.85,0.66,0.54,0.4,0.35,0.26],[0.18,0.09,0.07,0.04,0.04,0.06,0.08,0.17,0.27,0.43,0.48,0.58,0.55,0.68,0.67,0.68,0.69,0.75,0.71,0.53,0.56,0.42,0.3,0.2],[0.13,0.09,0.07,0.04,0.04,0.04,0.06,0.11,0.2,0.31,0.43,0.46,0.52,0.57,0.57,0.57,0.71,0.65,0.6,0.53,0.41,0.4,0.31,0.22]];
  var D=['M','T','W','T','F','S','S'],heat=root.querySelector('.heat'),html='';
  for(var d=0;d<7;d++){html+='<span class="lab">'+D[d]+'</span>';for(var h=0;h<24;h++){var v=H[d][h];html+='<span class="c'+(v===1?' peak':'')+'" style="background:'+(RB?'rgba(181,144,72,'+(0.06+v*0.94).toFixed(2):'rgba(255,255,255,'+(0.05+v*0.75).toFixed(2))+')"></span>';}}
  heat.innerHTML=html+'<span></span><span class="hr">12a</span><span class="hr">6a</span><span class="hr">12p</span><span class="hr">6p</span>';

  // static mode (reservebar.com Industry Insights article): no tapping. Each screen moves into its [data-screen="N"] slot with the guess answers shown; unslotted screens are dropped.
  if(MODE==='static'){
    [].slice.call(root.querySelectorAll('.guess')).forEach(function(g){g.classList.add('done');[].slice.call(g.querySelectorAll('.opt')).forEach(function(o){o.disabled=true;if(o.hasAttribute('data-right'))o.classList.add('right')})});
    [].slice.call(root.querySelectorAll('.s')).forEach(function(sc,k){var slot=document.querySelector('[data-screen="'+k+'"]');if(slot){sc.classList.add('on');slot.appendChild(sc)}});
    root.remove(); return;
  }
  var screens=[].slice.call(root.querySelectorAll('.s')),bars=root.querySelector('.bars'),hint=root.querySelector('.hint'),i=0;
  bars.innerHTML=screens.map(function(){return '<span><i></i></span>'}).join('');
  var segs=[].slice.call(bars.children);
  function show(n){i=Math.max(0,Math.min(screens.length-1,n));screens.forEach(function(s,k){s.classList.toggle('on',k===i);segs[k].classList.toggle('done',k<=i)});root.dataset.tone=screens[i].dataset.tone;hint.hidden=i>0;}
  root.addEventListener('click',function(e){if(e.target.closest('button,a'))return;var r=root.getBoundingClientRect();show(e.clientX-r.left<r.width*0.3?i-1:i+1);});
  document.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();show(i+1)}if(e.key==='ArrowLeft'){e.preventDefault();show(i-1)}});
  var x0=null;
  root.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
  root.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(dx<0?i+1:i-1)});
  [].slice.call(root.querySelectorAll('.guess')).forEach(function(g){var opts=[].slice.call(g.querySelectorAll('.opt'));opts.forEach(function(o){o.addEventListener('click',function(){opts.forEach(function(x){x.disabled=true;if(x.hasAttribute('data-right'))x.classList.add('right')});if(!o.hasAttribute('data-right'))o.classList.add('wrong');g.classList.add('done');});});});
  [].slice.call(root.querySelectorAll('[data-share]')).forEach(function(b){b.addEventListener('click',function(){var u=location.href;if(navigator.share){navigator.share({title:'2026, Uncorked',url:u}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(u);b.textContent='Link copied'}});});
  var restart=document.querySelector('[data-restart]'); if(restart) restart.addEventListener('click',function(){show(0);root.scrollIntoView({behavior:'smooth',block:'center'})});
  show(parseInt(new URLSearchParams(location.search).get('s'),10)||0);
})();
