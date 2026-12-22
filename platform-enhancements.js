(()=>{'use strict';
const STORE={daily:'nqt-daily-challenge-v1',history:'nqt-performance-history-v1'};
const read=(k,d)=>{try{return JSON.parse(localStorage.getItem(k)||'null')??d}catch(_){return d}};
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dateKey=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const style=document.createElement('style');
style.textContent=`
.extra-dashboard{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:22px 0}
.extra-card{min-width:0;padding:19px;border:1px solid var(--line);border-radius:17px;background:var(--surface);box-shadow:0 8px 24px #15395b10;backdrop-filter:blur(12px)}
.extra-card h3{margin:0 0 7px;font-size:18px}.extra-muted{color:var(--muted);font-size:13px}
.extra-actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.extra-actions button,.extra-card button{border:1px solid var(--line);border-radius:9px;padding:8px 11px;background:var(--bg);color:var(--fg);cursor:pointer}
.extra-card button.primary{background:var(--bar);color:white;border-color:var(--bar)}
.daily-option{display:block;width:100%;margin:7px 0;text-align:left}.daily-option:disabled{opacity:.75;cursor:default}
.extra-bars{display:grid;gap:10px;margin-top:14px}.extra-bar-row{display:grid;grid-template-columns:minmax(75px,1fr) 2fr 42px;align-items:center;gap:9px;font-size:12px}.extra-bar{height:9px;border-radius:99px;background:var(--line);overflow:hidden}.extra-bar i{display:block;height:100%;background:linear-gradient(90deg,#2784c6,#23ad9b);border-radius:99px}
.extra-topic-list{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.extra-topic-list button{font-size:12px}
.extra-archive-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin-top:12px}.extra-archive-list button{text-align:left}
.extra-animate{animation:extraRise .55s ease both}.extra-animate:nth-child(2){animation-delay:.07s}.extra-animate:nth-child(3){animation-delay:.14s}.extra-animate:nth-child(4){animation-delay:.21s}
@keyframes extraRise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
@media(max-width:700px){.extra-dashboard{grid-template-columns:1fr}.extra-card{padding:15px}}
@media(prefers-reduced-motion:reduce){.extra-animate{animation:none}}

.daily-modal-overlay{position:fixed;inset:0;z-index:99999;display:grid;place-items:center;padding:20px;background:rgba(8,18,32,.72);backdrop-filter:blur(8px);animation:dailyFadeIn .22s ease}
.daily-modal{width:min(100%,540px);max-height:min(88vh,760px);overflow:auto;padding:clamp(22px,4vw,34px);border:1px solid var(--line);border-radius:22px;background:var(--surface);color:var(--fg);box-shadow:0 28px 90px #0005;animation:dailyPopIn .28s cubic-bezier(.2,.8,.2,1)}
.daily-modal-kicker{color:var(--accent);font-size:11px;font-weight:850;letter-spacing:1.5px}
.daily-modal h2{margin:8px 0;font-size:clamp(23px,5vw,30px);letter-spacing:-.7px}
.daily-modal-subtitle,.daily-modal-feedback{color:var(--muted);font-size:13px;line-height:1.6}
.daily-modal-meta{margin:22px 0 10px;color:var(--accent);font-size:12px;font-weight:800}
.daily-modal-question{font-size:17px;line-height:1.6;font-weight:700}
.daily-modal-options{display:grid;gap:10px;margin:18px 0}
.daily-modal-options button{width:100%;padding:13px 15px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--fg);text-align:left;font-size:14px;font-weight:650;cursor:pointer;transition:border-color .15s,background .15s,transform .15s}
.daily-modal-options button:hover:not(:disabled){border-color:var(--accent);background:color-mix(in srgb,var(--accent) 8%,var(--surface));transform:translateY(-1px)}
.daily-modal-options button.is-wrong{border-color:#d97777;background:color-mix(in srgb,#d97777 10%,var(--surface));opacity:.7;cursor:default}
.daily-modal-feedback{min-height:22px;margin:12px 0 0}
.daily-modal-success{display:grid;place-items:center;width:54px;height:54px;margin-bottom:14px;border-radius:50%;background:#1d9b6530;color:#15945b;font-size:30px;font-weight:900}
@keyframes dailyFadeIn{from{opacity:0}to{opacity:1}}
@keyframes dailyPopIn{from{opacity:0;transform:translateY(14px) scale(.97)}to{opacity:1;transform:translateY(0) scale(1)}}
@media(prefers-reduced-motion:reduce){.daily-modal-overlay,.daily-modal{animation:none}}
`;
document.head.appendChild(style);
function getQuestions(){try{return (typeof S!=='undefined'&&Array.isArray(S))?S.filter(x=>Array.isArray(x.q)&&x.q.length).flatMap((sec,si)=>sec.q.map((q,qi)=>({section:sec.n,sectionIndex:si,index:qi,q}))).filter(x=>Array.isArray(x.q[1])&&Number.isInteger(x.q[2])):[]}catch(_){return []}}
function dashboard(){
 const host=document.querySelector('.box');if(!host||document.getElementById('extra-dashboard'))return;
 const questions=getQuestions(),key=dateKey(),daily=read(STORE.daily,{});
 if(daily.date!==key&&questions.length){const seed=Number(key.replaceAll('-',''));const item=questions[(seed*17)%questions.length];daily.date=key;daily.section=item.section;daily.index=item.index;daily.question=item.q;daily.done=false;daily.selected=null;localStorage.setItem(STORE.daily,JSON.stringify(daily))}
 const q=daily.question;
 if(daily.done&&daily.selected!==q?.[2]){daily.done=false;daily.selected=null;localStorage.setItem(STORE.daily,JSON.stringify(daily))}
 const history=read(STORE.history,[]),latest=history.slice(-6);
 const coding=typeof CODING_WARMUPS!=='undefined'&&Array.isArray(CODING_WARMUPS)?CODING_WARMUPS:[];
 const topics=[...new Set(coding.map(x=>x[1]).filter(Boolean))];
 const mockCards=[...document.querySelectorAll('.mock-card')];
 const section=document.createElement('section');section.id='extra-dashboard';section.className='extra-dashboard';
 section.innerHTML=`
 
 <article class="extra-card extra-animate"><h3>📊 Performance Analytics</h3><p class="extra-muted">Recent mock-test score trend saved in this browser</p>
 ${latest.length?'<div class="extra-bars">'+latest.map(x=>'<div class="extra-bar-row"><span>Mock '+esc(x.mock)+'</span><div class="extra-bar"><i style="width:'+Math.max(0,Math.min(100,Number(x.percent)||0))+'%"></i></div><b>'+esc(x.percent)+'%</b></div>').join('')+'</div>':'<p>No completed mock yet. Finish a test to build your score trend.</p>'}
 <p class="extra-muted">History is local to this browser; it is not a global ranking or cross-device sync.</p></article>
 <article class="extra-card extra-animate"><h3>🎯 Topic-wise Practice Arena</h3><p class="extra-muted">Filter the existing coding warm-up library by topic.</p><div class="extra-topic-list">${topics.map(t=>'<button data-extra-topic="'+esc(t)+'">'+esc(t)+'</button>').join('')||'<span class="extra-muted">Coding topic data unavailable.</span>'}</div><div class="extra-actions"><button class="primary" id="extra-open-coding">Open full Practice Arena</button></div></article>
 <article class="extra-card extra-animate"><h3>📚 Mock & Paper Archive</h3><p class="extra-muted">Quick access to the mock papers already available on this website.</p><div class="extra-archive-list">${mockCards.length?mockCards.map((c,i)=>'<button data-extra-mock="'+i+'">'+esc(c.innerText.trim().split('\n').slice(0,2).join(' · ')||('Mock '+(i+1)))+'</button>').join(''):'<span class="extra-muted">Mock cards appear here when available.</span>'}</div><p class="extra-muted">These are practice mocks, not verified official previous-year papers.</p></article>
 `;
 host.appendChild(section);
 if(q&&!daily.done){
  const modal=document.createElement('div');modal.id='daily-challenge-modal';modal.className='daily-modal-overlay';
  modal.innerHTML='<section class="daily-modal" role="dialog" aria-modal="true" aria-labelledby="daily-modal-title"><div class="daily-modal-kicker">DAILY PRACTICE</div><h2 id="daily-modal-title">⚡ Daily Challenge</h2><p class="daily-modal-subtitle">Solve today’s question to complete your daily challenge.</p><div class="daily-modal-meta">'+esc(daily.section)+' · Question '+(daily.index+1)+'</div><p class="daily-modal-question">'+esc(q[0])+'</p><div class="daily-modal-options">'+q[1].map((v,i)=>'<button type="button" data-daily-modal-option="'+i+'">'+String.fromCharCode(65+i)+'. '+esc(v)+'</button>').join('')+'</div><p class="daily-modal-feedback" id="daily-modal-feedback" aria-live="polite">Choose your answer. The challenge stays here until you solve it.</p></section>';
  document.body.appendChild(modal);
  modal.querySelectorAll('[data-daily-modal-option]').forEach(btn=>btn.addEventListener('click',()=>{
   const selected=Number(btn.dataset.dailyModalOption);
   const state=read(STORE.daily,{});
   if(state.date!==key||state.done)return;
   if(selected===q[2]){
    state.done=true;state.selected=selected;localStorage.setItem(STORE.daily,JSON.stringify(state));
    modal.querySelector('.daily-modal').innerHTML='<div class="daily-modal-success">✓</div><h2>Challenge completed!</h2><p>Correct answer. Your Daily Challenge is complete for today.</p>';
    setTimeout(()=>modal.remove(),1100);
   }else{
    modal.querySelector('#daily-modal-feedback').textContent='Not quite. Try again — the challenge will remain until you get it right.';
    btn.classList.add('is-wrong');btn.disabled=true;
   }
  }));
 }


 section.querySelectorAll('[data-extra-topic]').forEach(b=>b.onclick=()=>{const select=document.getElementById('warmup-topic');if(select){select.value=b.dataset.extraTopic;select.dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('warmup-search')?.scrollIntoView({behavior:'smooth',block:'center'});document.querySelector('.warmup-grid')?.scrollIntoView({behavior:'smooth',block:'start'})}else{document.querySelector('[data-hub="planner"]')?.scrollIntoView({behavior:'smooth',block:'center'});}});
 section.querySelector('#extra-open-coding')?.addEventListener('click',()=>{const target=document.querySelector('.warmup-grid')||document.querySelector('[data-hub="planner"]');target?.scrollIntoView({behavior:'smooth',block:'start'})});
 section.querySelectorAll('[data-extra-mock]').forEach(b=>b.onclick=()=>mockCards[+b.dataset.extraMock]?.click());
}
if(typeof home==='function'){const previousHome=home;home=function(){previousHome();dashboard()};home()}
})();
