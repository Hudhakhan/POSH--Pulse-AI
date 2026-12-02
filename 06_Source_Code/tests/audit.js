const {JSDOM, VirtualConsole}=require('./jsdom/node_modules/jsdom');
const fs=require('fs');
const html=fs.readFileSync('./live/index.html','utf8');
const errs=[];
const vc=new VirtualConsole();
vc.on('jsdomError',e=>errs.push('jsdomError: '+e.message));
vc.on('error',(...a)=>errs.push('console.error: '+a.join(' ')));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc});
const w=dom.window,d=w.document;
w.Element.prototype.scrollIntoView=function(){};
let prints=0; w.print=function(){prints++;};
w.addEventListener('error',e=>errs.push('error: '+(e.error&&e.error.message||e.message)));
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const ok=(label,cond,extra='')=>console.log((cond?'PASS':'FAIL')+' — '+label+(extra?'  ['+extra+']':''));

setTimeout(async()=>{
  const $=s=>d.querySelector(s);
  const rows=()=>[...d.querySelectorAll('#dashrows tr')];
  const cards=()=>[...d.querySelectorAll('#list .card')];
  const firstRow=()=>rows()[0] && rows()[0].children[0].textContent.trim();

  // --- 1 language switch (all three) ---
  ok('starts in English', d.documentElement.lang==='en', d.querySelector('h1').textContent.trim());
  d.getElementById('lang').click(); await wait(50);
  ok('switch 1 -> Telugu', d.documentElement.lang==='te' && /స్థానిక/.test(d.querySelector('h1').textContent));
  d.getElementById('lang').click(); await wait(50);
  ok('switch 2 -> Hindi', d.documentElement.lang==='hi' && /स्थानीय/.test(d.querySelector('h1').textContent));
  ok('Hindi table header', /ज़िला/.test($('#dashtable thead th').textContent));
  ok('Hindi KPI count', /में/.test($('#k-tenure').innerHTML));
  d.getElementById('lang').click(); await wait(50);
  ok('switch 3 -> back to English', d.documentElement.lang==='en' && /Local Committee Finder/.test(d.querySelector('h1').textContent));

  // --- 2 map ---
  const paths=[...d.querySelectorAll('#mapsvg path')];
  ok('map drawn with 33 districts', paths.length===33);
  const hyd=paths.find(p=>p.getAttribute('data-d')==='Hyderabad');
  hyd.dispatchEvent(new w.MouseEvent('click',{bubbles:true})); await wait(80);
  ok('map click opens Hyderabad card', cards().length===1 && cards()[0].querySelector('.dname').textContent.includes('Hyderabad') && cards()[0].classList.contains('open'));
  ok('map click fills info panel', /Hyderabad/.test($('#mapinfo').textContent) && /040-23202813/.test($('#mapinfo').textContent));
  ok('map click highlights district', d.querySelectorAll('#mapsvg path.sel').length===1 && d.querySelector('#mapsvg path.sel').getAttribute('data-d')==='Hyderabad');
  const kam=paths.find(p=>p.getAttribute('data-d')==='Khammam');
  kam.dispatchEvent(new w.MouseEvent('click',{bubbles:true})); await wait(80);
  ok('second map click switches', d.querySelector('#mapsvg path.sel').getAttribute('data-d')==='Khammam' && /08742-224641/.test($('#mapinfo').textContent));

  // map + Hindi together
  d.getElementById('lang').click(); d.getElementById('lang').click(); await wait(80); // -> hi
  const wgl=paths.find(p=>p.getAttribute('data-d')==='Warangal');
  wgl.dispatchEvent(new w.MouseEvent('click',{bubbles:true})); await wait(80);
  ok('map click in Hindi keeps Hindi labels', /सदस्य/.test($('#mapinfo').textContent) && /Warangal/.test($('#mapinfo').textContent), $('#mapinfo').textContent.slice(0,60));
  d.getElementById('lang').click(); await wait(60); // -> en

  // --- 3 dashboard sorting ---
  const yrs=d.querySelector('#dashtable thead th[data-sort="years"]');
  const before=firstRow();
  yrs.click(); await wait(50);
  const asc=firstRow();
  yrs.click(); await wait(50);
  const desc=firstRow();
  ok('sort by years changes order', asc!==desc && asc!==before, before+' -> '+asc+' -> '+desc);
  ok('sort arrow shown', !!yrs.querySelector('.ar'));
  const dist=d.querySelector('#dashtable thead th[data-sort="district"]');
  dist.click(); await wait(50);
  ok('sort by district gives A–Z', firstRow()==='Adilabad', firstRow());
  const concerns=d.querySelector('#dashtable thead th[data-sort="grade"]');
  concerns.click(); await wait(50);
  ok('sort by concerns works', rows().length===33, firstRow());

  // --- 4 dashboard row click ---
  const target=rows().find(r=>r.getAttribute('data-d')==='Nizamabad');
  target.dispatchEvent(new w.MouseEvent('click',{bubbles:true})); await wait(80);
  ok('table row click opens district', cards().length===1 && cards()[0].querySelector('.dname').textContent.includes('Nizamabad') && cards()[0].classList.contains('open'));

  // --- 5 card head toggles ---
  const head=cards()[0].querySelector('.head');
  head.click(); await wait(30);
  const closed=!cards()[0].classList.contains('open');
  head.click(); await wait(30);
  ok('card header toggles open/closed', closed && cards()[0].classList.contains('open'));

  // --- 6 suggestion chips ---
  const chipSel='.chips button, #chips button, .suggest button';
  let chips=[...d.querySelectorAll(chipSel)];
  const msgsBefore=d.querySelector('#log, .msgs, #msgs').children.length;
  let chipsWorked=0;
  for (const c of chips.slice(0,4)) {
    const n0=d.querySelector('#log, .msgs, #msgs').children.length;
    c.click(); await wait(200);
    if (d.querySelector('#log, .msgs, #msgs').children.length>n0) chipsWorked++;
  }
  ok('all suggestion chips answer', chipsWorked===4, chipsWorked+'/4');

  // --- 7 Ask button (click, not Enter) ---
  const ask=d.getElementById('ask');
  const n1=d.querySelector('#log, .msgs, #msgs').children.length;
  ask.value='Adilabad';
  d.getElementById('send').click(); await wait(250);
  const msgsTxt=d.querySelector('#log, .msgs, #msgs').textContent;
  ok('Ask button sends query', d.querySelector('#log, .msgs, #msgs').children.length>n1 && /Adilabad Local Committee sits at/.test(msgsTxt));
  ok('Ask button clears the box', ask.value==='');

  // --- 8 search box: filter while typing, Enter jump, clear ---
  const q=d.getElementById('q');
  q.value='kam'; q.dispatchEvent(new w.Event('input',{bubbles:true})); await wait(60);
  ok('typing filters the list', cards().length>=1 && cards().length<33, cards().length+' cards');
  q.value=''; q.dispatchEvent(new w.Event('input',{bubbles:true})); await wait(60);
  ok('clearing the box restores all 33', cards().length===33, cards().length+' cards');

  // --- 9 guide open / close / print ---
  d.getElementById('openguide').click(); await wait(60);
  const gw=d.getElementById('guidewrap');
  ok('guide opens', gw.classList.contains('show'));
  ok('guide prints a date', /\d/.test(d.querySelector('.gdate').textContent) && d.querySelector('.gdate').textContent.length>5, d.querySelector('.gdate').textContent);
  ok('guide shows one language only', ['en','te','hi'].filter(c=>w.getComputedStyle(d.querySelector('.guidecard .'+c)).display!=='none').join(',')==='en');
  d.getElementById('printguide').click(); await wait(50);
  ok('print button calls the printer', prints===1, 'print calls: '+prints);
  d.getElementById('closeguide').click(); await wait(50);
  ok('guide closes', !gw.classList.contains('show'));
  d.getElementById('openguide').click(); await wait(40);
  d.getElementById('closeguide').click(); await wait(40);
  ok('guide re-opens and closes again', !gw.classList.contains('show'));

  // --- 10 language switch keeps the open district ---
  const qv=q.value;
  d.getElementById('lang').click(); await wait(60);
  ok('switch keeps the typed district and its card', q.value===qv && cards().length>=1, q.value+' / '+cards().length+' cards');

  console.log('errors:', errs.length, errs.slice(0,4));
},1200);
