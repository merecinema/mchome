/* =====================================================================
   COMEMC 영어 포털 시안 — 세 시안이 함께 쓰는 스크립트(단일 소스)
   · 시안 전용 장치: 390 미리 보기 iframe(?only=), 움직임 줄이기 미리 보기, 알림
   · 가상 자료: 초기(영화 6편·영화관 3곳) / 성장 후(영화 60편·영화관 30곳)
   · 영화 카드 → 영화관(스킨) 안 영화 페이지로 들어가는 연결 1단계
   · Release your films → 창작자 첫 화면(영화관 만들기 1단계)
   각 시안은 PORTAL.init({home(el,state,order){… return cleanup}}) 하나만 넘긴다.
   ===================================================================== */
(()=>{
const SPRITE=`<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m15.5 15.5 5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M14.5 5.5 8 12l6.5 6.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-prev" viewBox="0 0 24 24"><path d="M14.5 5.5 8 12l6.5 6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-next" viewBox="0 0 24 24"><path d="M9.5 5.5 16 12l-6.5 6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-down" viewBox="0 0 24 24"><path d="M5.5 9.5 12 16l6.5-6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></symbol>
<symbol id="i-pause" viewBox="0 0 24 24"><path d="M7 5h3.4v14H7zM13.6 5H17v14h-3.4z" fill="currentColor"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></symbol>
<symbol id="i-mute" viewBox="0 0 24 24"><path d="M4 9.2v5.6h3.8L13 19V5L7.8 9.2H4z" fill="currentColor"/><path d="m16.5 9.5 5 5m0-5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
<symbol id="i-vol" viewBox="0 0 24 24"><path d="M4 9.2v5.6h3.8L13 19V5L7.8 9.2H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.6 6a8.6 8.6 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
</svg>`;
document.body.insertAdjacentHTML('afterbegin',SPRITE);
const ic=(id,cls='i')=>`<svg class="${cls}" aria-hidden="true"><use href="#${id}"/></svg>`;

/* ===== 시안 전용 장치 ===== */
const P=new URLSearchParams(location.search),root=document.documentElement;
const only=P.get('only');
const rm=()=>root.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
if(only){
  root.classList.add('embed');
  document.querySelectorAll('[data-screen]').forEach(s=>{if(s.dataset.screen!==only)s.remove();});
}else{
  if(innerWidth>=900){const base=location.href.split(/[?#]/)[0];
    document.querySelectorAll('iframe[data-src]').forEach(f=>{f.src=base+f.dataset.src;});}
  const rb=document.querySelector('[data-rm-toggle]');
  if(rb)rb.addEventListener('click',()=>{const on=!root.classList.contains('rm');root.classList.toggle('rm',on);rb.setAttribute('aria-pressed',on);
    document.querySelectorAll('iframe').forEach(f=>{try{f.contentWindow.postMessage({mk:'rm',on},'*');}catch(_){}});
    document.dispatchEvent(new CustomEvent('mk-rm'));});
}
addEventListener('message',e=>{const d=e.data;if(d&&d.mk==='rm'){root.classList.toggle('rm',d.on);document.dispatchEvent(new CustomEvent('mk-rm'));}});
const tEl=document.createElement('div');tEl.className='toast';tEl.setAttribute('role','status');document.body.appendChild(tEl);let tm;
const toast=m=>{tEl.textContent=m;tEl.classList.add('on');clearTimeout(tm);tm=setTimeout(()=>tEl.classList.remove('on'),1700);};
const press=(btns,el)=>btns.forEach(b=>b.setAttribute('aria-pressed',b===el));

/* ===== 가상 자료(맑은시네마 5편 중 로그인 전 피드에 보이는 3편 + 가상 영화관 2곳) ===== */
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619);}return h>>>0;};
const CIN={
  mere:{id:'mere',name:'MereCinema',skin:'a',c:['#02C6F8','#0B3A55']},
  haneul:{id:'haneul',name:'Studio Haneul',skin:'b',c:['#E3C9A0','#5A2F22']},
  lumen:{id:'lumen',name:'Lumen Lab',skin:'c',c:['#9FB3E8','#1D2A55']},
};
const W1=['Northlight','Harbor','Kite','Ember','Atlas','Quiet Field','Cobalt','Saltmarsh','Orbit','Juniper','Tidewater','Halcyon','Marrow','Lantern','Foxglove','Granite','Paper Crane','Vesper','Monsoon','Low Tide','Wild Rice','Static','Morrow','Meridian','Fable','Driftless','Second Shift'];
const W2=['Pictures','Films','Studio','Cinema','Lab','Works'];
W1.forEach((w,i)=>{const h=(i*47+20)%360;CIN['g'+i]={id:'g'+i,name:w+' '+W2[i%6],skin:'abc'[i%3],c:[`hsl(${h} 62% 64%)`,`hsl(${(h+40)%360} 48% 22%)`]};});
const CIDS=Object.keys(CIN);
const EARLY=[
  {id:'salt',t:'Salt Wind',c:'haneul',y:2026,rt:24,r:12,off:1,g:['#1a1410','#6e5640','#e3c9a0'],sx:'30%',fx:'62%'},
  {id:'moon',t:'Paper Moon Protocol',c:'lumen',y:2026,rt:41,r:12,off:3,g:['#0a0f1f','#2b3a6b','#9fb3e8'],sx:'72%',fx:'22%'},
  {id:'arch',t:'Archaeology of Love',c:'mere',y:2023,rt:163,r:15,off:5,g:['#2a1c20','#7d4f45','#d6ab84']},
  {id:'poss',t:'Possible Changes',c:'mere',y:2005,rt:114,r:12,off:5,g:['#0b1425','#1c3657','#6b8bb0'],fx:'70%'},
  {id:'han',t:'Han River',c:'mere',y:2016,rt:86,r:12,off:5,g:['#051c26','#0e4a60','#4aaec4'],fx:'46%'},
  {id:'ferry',t:'Night Ferry',c:'haneul',y:2025,rt:17,r:12,off:7,g:['#08121a','#173445','#7fb0c2'],sx:'40%',fx:'72%'},
];
const TT=['The Last Ferry','Glass Orchard','Small Hours','Weather for Ghosts','Undertow','A Field in Winter','Signal Lost','Copper Sun','The Quiet Year','Second Moon','Driftwood','Ninety Days North','Ash and Honey','The Long Table','Blue Hour','Margins','Room Tone','Kites over Busan','The Cartographer','Neon Psalm','Afterimage','Salt Year','Thin Ice','Hollow Bells','Paper Tigers','Low Orbit','Seventeen Summers','Monsoon Letters','A Map of Rain','Lucid','The Night Shift','Orchard Road','Echo Chamber','Ten Thousand Doors','The Weight of Snow','Velvet Static','Harbor Lights','White Noise Lullaby','Last Train to Gangneung','Iron Garden','The Understudy','Moth','Fault Lines','Year of the Horse','Little Earthquakes','Open Water','Mirror Test','The Saltworks','Dear Machine','Ghost Light','Sundown','A Quiet Engine','Wildflower Protocol','The Projectionist'];
const RTS=[14,22,96,108,31,87,124,9,73,118];
const GEN=TT.map((t,k)=>{const h=hash(t),hu=h%360,s=26+h%22;
  return {id:'f'+k,t,c:CIDS[3+((k*7)%(CIDS.length-3))],y:2026-(k%9===4?1:0),rt:RTS[k%10],r:[12,15,12,15,12][k%5],off:Math.floor(k/3),
    g:[`hsl(${hu} ${s+8}% 8%)`,`hsl(${hu} ${s}% 27%)`,`hsl(${(hu+18)%360} ${s+10}% 64%)`],sx:(20+h%60)+'%',fx:(14+(h>>8)%70)+'%'};});
const norm=f=>({...f,cin:CIN[f.c],date:new Date(2026,11,23-f.off).toLocaleDateString('en-US',{month:'short',day:'numeric'}),score:hash(f.id+'r')});
const E=EARLY.map(norm),ALL=[...E,...GEN.map(norm)].sort((a,b)=>a.off-b.off);
const FOLLOW=new Set(['mere','haneul','lumen','g4','g11']);
const BY=Object.fromEntries(ALL.map(f=>[f.id,f]));
const films=(state='early',order='latest')=>{
  let L=state==='grown'?[...ALL]:[...E];
  if(order==='rising')L.sort((a,b)=>a.score-b.score);
  if(order==='following')L=L.filter(f=>FOLLOW.has(f.c));
  return L;
};
const cinemas=state=>state==='grown'?CIDS.map(k=>CIN[k]):['mere','haneul','lumen'].map(k=>CIN[k]);

/* ===== 표시 도우미 ===== */
const styleOf=f=>`--g0:${f.g[0]};--g1:${f.g[1]};--g2:${f.g[2]};--sx:${f.sx||'64%'};--fx:${f.fx||'30%'}`;
/* 등급 자리: 나라별 진열 — 실제 값은 보는 나라의 등급 체계에서 옴. 시안 글자는 자리 표시 */
const RT_PH={12:'13+',15:'16+',19:'18+'};
const rt=r=>`<i class="rt" title="Rating (varies by country)">${RT_PH[r]||'(rating)'}</i>`;
const av=c=>`<span class="av" style="--c1:${c.c[0]};--c2:${c.c[1]}" aria-hidden="true">${c.name[0]}</span>`;
const runtime=m=>m>=60?`${Math.floor(m/60)}h ${String(m%60).padStart(2,'0')}m`:`${m}m`;
const meta=f=>`${f.y} · ${runtime(f.rt)}`;
const FOOT=`<footer class="pfoot"><nav aria-label="Legal"><a href="#" data-toast="시안 — 약관">Terms</a><a href="#" data-toast="시안 — 처리방침"><b>Privacy</b></a><a href="#" data-toast="시안 — 환불 규정">Refunds</a><a href="#" data-toast="시안 — FAQ">FAQ</a></nav><p>(Business information — same items as the SCENAVERSE footer)</p></footer>`;
const head=(cls='',extra='')=>`<header class="phd ${cls}">
  <a class="wm" href="#" data-toast="시안 — 포털 첫 화면">COMEMC</a>
  <form class="search" role="search">${ic('i-search')}<input type="search" aria-label="Search" placeholder="Search films and cinemas"></form>
  <div class="phd-end">${extra}<button class="icon-btn m-only" type="button" aria-label="Search" data-toast="시안 — 검색">${ic('i-search')}</button><a class="btn btn-ghost btn-sm" href="#" data-toast="시안 — 로그인">Sign in</a></div>
</header>`;
document.addEventListener('submit',e=>{if(e.target.matches('.search')){e.preventDefault();toast('시안 — 검색 결과');}});
const tabs=(order,withFollow=true)=>`<div class="tabs" role="group" aria-label="Sort">${[['latest','Latest'],['rising','Rising'],...(withFollow?[['following','Following']]:[])].map(([k,n])=>`<button type="button" data-order="${k}" aria-pressed="${order===k}">${n}</button>`).join('')}</div>`;

/* ===== 영화관(스킨) 안 영화 페이지 ===== */
const pbar=f=>`<div class="pbar"><button class="icon-btn" type="button" data-close aria-label="Back">${ic('i-back')}</button><span class="wm">COMEMC</span><span class="sep" aria-hidden="true">/</span><span class="cin">${av(f.cin)}<span>${f.cin.name}</span></span><button class="btn btn-ghost btn-sm follow" type="button" data-follow aria-pressed="false">Follow</button></div>`;
const price=`<span class="price">(price)<small>(viewing period)</small></span>`;
const filmPage=f=>{const st=styleOf(f),c=f.cin;
  if(c.skin==='b')return `<div class="sk-b"><div class="hero"><span class="still" style="${st}"></span></div><div class="in">
    <div><span class="cn">${c.name}</span><h1>${f.t}</h1></div>
    <div><dl class="rows"><div><dt>Year</dt><span class="ld" aria-hidden="true"></span><dd>${f.y}</dd></div><div><dt>Runtime</dt><span class="ld" aria-hidden="true"></span><dd>${f.rt} min</dd></div><div><dt>Rating</dt><span class="ld" aria-hidden="true"></span><dd>${rt(f.r)}</dd></div><div><dt>Ticket</dt><span class="ld" aria-hidden="true"></span><dd>(price) · (viewing period)</dd></div></dl>
    <div class="acts"><button class="btn btn-paper" type="button" data-toast="시안 — 결제(Paddle)로">Buy ticket</button><button class="btn btn-paperline" type="button" data-toast="시안 — 예고편 재생">Trailer</button></div></div></div></div>`;
  if(c.skin==='c')return `<div class="sk-c" style="${st}"><div class="glow" aria-hidden="true"></div>
    <a class="still scr" href="#" style="${st}" data-toast="시안 — 예고편 재생"><span class="play-dot">${ic('i-play')}</span><span class="vh">Trailer</span></a>
    <h1>${f.t}</h1><p class="meta">${meta(f)} · ${rt(f.r)}</p>
    <div class="buy">${price}<button class="btn btn-aqua" type="button" data-toast="시안 — 결제(Paddle)로">Buy ticket</button></div><div class="seats" aria-hidden="true"></div></div>`;
  return `<div class="sk-a" style="${st}"><p class="sign">${c.name}</p><div class="lay">
    <div class="frame"><span class="poster" style="${st}"></span></div>
    <div><h1>${f.t}</h1><p class="meta">${meta(f)} · ${rt(f.r)}</p><p class="syn">(Synopsis)</p>
    <a class="still" href="#" style="${st}" data-toast="시안 — 예고편 재생"><span class="play-dot">${ic('i-play')}</span><span class="vh">Trailer</span></a>
    <div class="buy">${price}<button class="btn btn-aqua" type="button" data-toast="시안 — 결제(Paddle)로">Buy ticket</button></div></div></div></div>`;
};

/* ===== 창작자 첫 화면 ===== */
const makeHTML=()=>`<div class="make">
  <div class="make-top"><span class="wm">COMEMC</span><ol class="steps" aria-label="Steps"><li aria-current="step"><i></i>Cinema</li><li><i></i>Film</li><li><i></i>Release</li></ol><button class="icon-btn x" type="button" data-close aria-label="Close">${ic('i-close')}</button></div>
  <div class="make-lay">
    <form class="mform" novalidate>
      <h1>Your cinema</h1>
      <label class="fld"><span>Cinema name</span><input name="nm" maxlength="40" autocomplete="organization" placeholder="Northlight Pictures"></label>
      <label class="fld"><span>Address</span><span class="addr"><b>comemc.net/</b><input name="slug" maxlength="30" placeholder="northlight" autocapitalize="off" spellcheck="false"></span></label>
      <fieldset class="skins"><legend>Skin</legend><div class="opts">
        ${[['a','Lobby'],['b','Showtimes'],['c','House Lights']].map(([k,n],i)=>`<label><input type="radio" name="skin" value="${k}"${i?'':' checked'}><span class="sth ${k}" aria-hidden="true"></span><span class="nm">${n}</span></label>`).join('')}
      </div></fieldset>
      <button class="btn btn-aqua btn-block" type="submit">Continue</button>
    </form>
    <div class="mprev" data-skin="a" aria-hidden="true">
      <div class="pv-a"><span class="nm" data-pv></span><span class="fr"><i></i><i></i><i></i></span></div>
      <div class="pv-b"><span class="nm" data-pv></span><span class="clock">NOW SHOWING</span><span class="row"></span><span class="row" style="width:80%"></span><span class="row" style="width:64%"></span><span class="row" style="width:72%"></span></div>
      <div class="pv-c"><span class="scr"><span class="nm" data-pv></span></span><span class="seats"></span></div>
      <span class="pv-url" data-url></span>
    </div>
  </div></div>`;
const slugify=s=>s.toLowerCase().normalize('NFKD').replace(/[^\w\s-]/g,'').trim().replace(/[\s_]+/g,'-').slice(0,30);
const bindMake=el=>{const nm=el.querySelector('[name=nm]'),sl=el.querySelector('[name=slug]'),pv=el.querySelector('.mprev');let touched=false;
  const up=()=>{const v=nm.value.trim();el.querySelectorAll('[data-pv]').forEach(n=>{n.textContent=v||'Your cinema';n.style.opacity=v?1:.42;});
    if(!touched)sl.value=slugify(v);el.querySelector('[data-url]').textContent='comemc.net/'+(sl.value||'…');};
  nm.addEventListener('input',up);sl.addEventListener('input',()=>{touched=true;up();});
  el.querySelectorAll('[name=skin]').forEach(r=>r.addEventListener('change',()=>{pv.dataset.skin=r.value;}));
  el.querySelector('form').addEventListener('submit',e=>{e.preventDefault();toast('시안 — 다음 단계: 2 Film(영화 올리기)');});
  up();};

/* ===== 덮개(영화관으로 들어가기 / 창작자 첫 화면) ===== */
let ov=null,back=null;
const getOv=()=>{if(!ov){ov=document.createElement('div');ov.className='ov';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');document.body.appendChild(ov);}return ov;};
const show=label=>{const o=getOv();o.setAttribute('aria-label',label);o.classList.add('on');o.scrollTop=0;
  [...document.body.children].forEach(c=>{if(c!==o&&c!==tEl&&c.tagName!=='SCRIPT')c.inert=true;});
  root.style.overflow='hidden';const b=o.querySelector('[data-close]');if(b)b.focus({preventScroll:true});};
const fly=(src,css,done)=>{if(!src||rm()){done();return;}
  const r=src.getBoundingClientRect(),br=getComputedStyle(src).borderRadius||'0px';
  const d=document.createElement('div');d.className='fly '+(css.cls||'');d.style.cssText=(css.style||'')+`;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;aspect-ratio:auto;border-radius:${br}`;
  document.body.appendChild(d);d.getBoundingClientRect();
  Object.assign(d.style,{left:'0px',top:'0px',width:innerWidth+'px',height:innerHeight+'px',borderRadius:'0px'});
  if(css.to)d.style.background=css.to;
  setTimeout(()=>{done();d.style.opacity='0';setTimeout(()=>d.remove(),400);},640);};
const openFilm=(f,src)=>{back=document.activeElement;const o=getOv();o.innerHTML=pbar(f)+filmPage(f);
  fly(src,{cls:'still',style:styleOf(f)},()=>show(f.cin.name+' — '+f.t));};
const openMake=src=>{back=document.activeElement;const o=getOv();o.innerHTML=makeHTML();bindMake(o);
  fly(src,{style:'background:var(--aqua);transition-property:left,top,width,height,border-radius,opacity,background-color',to:'#0B1425'},()=>{show('Release your films');const i=o.querySelector('[name=nm]');if(i&&innerWidth>=900)i.focus({preventScroll:true});});};
const closeOv=()=>{if(!ov||!ov.classList.contains('on'))return false;ov.classList.remove('on');ov.innerHTML='';
  [...document.body.children].forEach(c=>{c.inert=false;});root.style.overflow='';if(back&&back.focus)back.focus({preventScroll:true});return true;};

document.addEventListener('click',e=>{
  const fl=e.target.closest('[data-film]');
  if(fl){e.preventDefault();openFilm(BY[fl.dataset.film],fl.querySelector('[data-fly]')||fl);return;}
  const rl=e.target.closest('[data-release]');
  if(rl){e.preventDefault();openMake(rl);return;}
  if(e.target.closest('[data-close]')){e.preventDefault();if(!closeOv())toast('시안 — 포털로 돌아감');return;}
  const fw=e.target.closest('[data-follow]');
  if(fw){const on=fw.getAttribute('aria-pressed')!=='true';fw.setAttribute('aria-pressed',on);fw.textContent=on?'Following':'Follow';return;}
  const tt=e.target.closest('[data-toast]');
  if(tt){e.preventDefault();toast(tt.dataset.toast);}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeOv();});

/* ===== 시작 ===== */
const init=opts=>{
  let state=P.get('state')==='grown'?'grown':'early',order='latest',clean=null;
  const home=document.getElementById('home');
  const render=()=>{if(!home)return;if(clean)clean();clean=opts.home(home,state,order)||null;};
  const sb=[...document.querySelectorAll('[data-set-state]')];
  sb.forEach(b=>{b.setAttribute('aria-pressed',b.dataset.setState===state);b.addEventListener('click',()=>{state=b.dataset.setState;order='latest';press(sb,b);render();});});
  if(home)home.addEventListener('click',e=>{const o=e.target.closest('[data-order]');if(!o)return;order=o.dataset.order;render();
    const t=home.querySelector(`[data-order="${order}"]`);if(t)t.focus({preventScroll:true});});
  document.addEventListener('mk-rm',render);
  render();
  const fs=document.getElementById('film-static');
  if(fs){const fb=[...document.querySelectorAll('[data-set-film]')];
    const put=id=>{fs.innerHTML=pbar(BY[id])+filmPage(BY[id]);};
    const first=P.get('film')||'arch';put(first);
    fb.forEach(b=>{b.setAttribute('aria-pressed',b.dataset.setFilm===first);b.addEventListener('click',()=>{put(b.dataset.setFilm);press(fb,b);});});}
  const ms=document.getElementById('make-static');
  if(ms){ms.innerHTML=makeHTML();bindMake(ms);}
};

window.PORTAL={P,rm,toast,ic,films,cinemas,byId:id=>BY[id],styleOf,rt,av,runtime,meta,head,tabs,FOOT,init};
})();
