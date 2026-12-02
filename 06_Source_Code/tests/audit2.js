const {JSDOM}=require('./jsdom/node_modules/jsdom');
const fs=require('fs');
const dom=new JSDOM(fs.readFileSync('./live/index.html','utf8'),{runScripts:'dangerously',pretendToBeVisual:true});
const w=dom.window,d=w.document;
w.Element.prototype.scrollIntoView=function(){};w.print=function(){};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const ok=(l,c,x='')=>console.log((c?'PASS':'FAIL')+' — '+l+(x?'  ['+x+']':''));
setTimeout(async()=>{
  const q=d.getElementById('q');
  q.value='Khammam'; q.dispatchEvent(new w.Event('input',{bubbles:true}));
  q.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}));
  await wait(120);
  const cards=()=>[...d.querySelectorAll('#list .card')];
  ok('Enter opens Khammam', cards().length===1 && cards()[0].classList.contains('open'));
  d.getElementById('lang').click(); await wait(80);
  ok('Telugu switch keeps the district', q.value==='Khammam' && cards().length===1 && cards()[0].classList.contains('open'), q.value);
  ok('card text is Telugu after switch', /కార్యాలయం/.test(cards()[0].textContent));
  d.getElementById('lang').click(); await wait(80);
  ok('Hindi switch keeps it too', q.value==='Khammam' && /दफ़्तर/.test(cards()[0].textContent), q.value);

  d.getElementById('openguide').click(); await wait(80);
  const gw=d.getElementById('guidewrap');
  ok('guide open in Hindi', gw.classList.contains('show'));
  ok('guide date in Hindi', /[\u0900-\u097F]/.test(d.querySelector('.gdate').textContent) && /2026/.test(d.querySelector('.gdate').textContent), d.querySelector('.gdate').textContent);
  const vis=()=>['en','te','hi'].filter(c=>w.getComputedStyle(d.querySelector('.guidecard .'+c)).display!=='none').join(',');
  ok('only Hindi guide block shown', vis()==='hi', vis());
  d.getElementById('lang').click(); await wait(80); // -> en
  ok('guide stays open after switching back', gw.classList.contains('show') && vis()==='en', vis()+' / date: '+d.querySelector('.gdate').textContent);
  // pills: are they presented as clickable?
  const pill=d.querySelector('.pills .pill');
  ok('hero pills are not buttons (no pointer/click)', pill.tagName==='SPAN' && w.getComputedStyle(pill).cursor!=='pointer', pill.tagName+' cursor='+w.getComputedStyle(pill).cursor);
},1000);
