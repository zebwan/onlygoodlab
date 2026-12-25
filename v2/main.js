(()=>{const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,fine=matchMedia('(hover:hover)').matches;
let lenis=null;if(window.Lenis&&!calm&&fine){lenis=new Lenis({lerp:.1,anchors:true});const t=n=>{lenis.raf(n);requestAnimationFrame(t)};requestAnimationFrame(t)}
/* ---- statements: every line starts blacked out, then is typed clear */
const split=el=>{if(!el._src)el._src=el.innerHTML;el.innerHTML=el._src;const words=[];
 const walk=(n,b)=>{n.childNodes.forEach(c=>{if(c.nodeType===3)(c.textContent.match(/\s+|[^\s-]+-*|-+/g)||[]).forEach(w=>words.push({w,b}));else walk(c,1)})};walk(el,0);
 el.innerHTML='';const sp=words.map(o=>{const s=document.createElement(o.b?'b':'span');s.textContent=o.w;el.append(s);return{...o,s}});
 const lines=[];let top=null;sp.forEach(o=>{if(!o.w.trim()){if(lines.length)lines.at(-1).push(o);return}const y=o.s.offsetTop;if(top===null||y>top+8){lines.push([]);top=y}lines.at(-1).push(o)});
 const label=el.textContent;el.innerHTML='';lines.forEach((l,i)=>{while(l.length&&!l.at(-1).w.trim())l.pop();const ln=document.createElement('span');ln.className='ln';const txt=document.createElement('span');l.forEach(o=>{const s=document.createElement(o.b?'b':'span');s.textContent=o.w;txt.append(s)});ln.append(txt);if(!el._done&&!calm)ln.append(document.createElement('i'));el.append(ln);if(i<lines.length-1)el.append(' ')});};
const run=el=>{el._done=1;$$('.ln',el).forEach((l,i)=>{const n=l.textContent.length;const d=Math.max(260,n*15),w=i*230;l.style.setProperty('--d',d+'ms');l.style.setProperty('--w',w+'ms');l.classList.add('go');
 const W=l.offsetWidth;l.animate([{opacity:1,transform:'none'},{opacity:1,transform:`translateX(${W}px)`}],{pseudoElement:'::after',duration:d,delay:w,easing:'linear',fill:'none'});
 if(i===$$('.ln',el).length-1)l.animate([1,0,1,0].map(o=>({opacity:o,transform:`translateX(${W+4}px)`})),{pseudoElement:'::after',duration:900,delay:w+d,easing:'steps(1)',fill:'none'})})};
const st=$$('[data-redact]');const ready=()=>{st.forEach(split);
 if(calm)return;const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){io.unobserve(x.target);setTimeout(()=>run(x.target),120)}}),{rootMargin:'0px 0px -12% 0px',threshold:.15});st.forEach(e=>io.observe(e));
 let vw=innerWidth,t;addEventListener('resize',()=>{if(innerWidth===vw)return;vw=innerWidth;clearTimeout(t);t=setTimeout(()=>st.forEach(split),120)})};
(document.fonts&&document.fonts.ready?Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,1500))]):Promise.resolve()).then(ready);
/* ---- phone menu */
const menu=$('#menu'),bg=$('.burger');$$('nav a',menu).forEach((a,i)=>a.style.setProperty('--i',i));let cyc;
const faces=['Inter,Arial,sans-serif','Georgia,serif','ui-monospace,Menlo,monospace','"Times New Roman",serif','Impact,"Arial Narrow",sans-serif','Inter,Arial,sans-serif'];
const toggle=o=>{menu.classList.toggle('open',o);menu.inert=!o;menu.setAttribute('aria-hidden',!o);bg.setAttribute('aria-expanded',o);document.documentElement.style.overflow=o?'hidden':'';lenis&&(o?lenis.stop():lenis.start());clearInterval(cyc);if(o){$('.menu-x').focus({preventScroll:true});let k=0;if(!calm)cyc=setInterval(()=>{const m=$('.menu-mark');k=(k+1)%faces.length;m.style.fontFamily=faces[k]},420)}else bg.focus({preventScroll:true})};
bg.onclick=()=>toggle(true);$('.menu-x').onclick=()=>toggle(false);$$('nav a',menu).forEach(a=>a.addEventListener('click',()=>toggle(false)));addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open'))toggle(false)});
/* ---- badges follow the pointer over the services */
const bs=Object.fromEntries($$('.badge').map(b=>[b.dataset.b,b]));if(fine&&Object.keys(bs).length){let x=0,y=0,cx=0,cy=0,on=null,go=0;const loop=()=>{cx+=(x-cx)*.16;cy+=(y-cy)*.16;Object.values(bs).forEach(b=>{b.style.transform=`translate(${cx}px,${cy}px) translate(-50%,-50%)`});if(on||Math.abs(x-cx)>.5||Math.abs(y-cy)>.5)requestAnimationFrame(loop);else go=0};
 const set=k=>{if(k===on)return;on=k;Object.entries(bs).forEach(([n,b])=>b.classList.toggle('on',n===k))};
 addEventListener('pointermove',e=>{const was=on;x=e.clientX;y=e.clientY;const r=e.target.closest&&e.target.closest('.srow');if(r&&!was){cx=x;cy=y}set(r?r.dataset.badge:null);if(r&&!go){go=1;loop()}},{passive:true});
 addEventListener('scroll',()=>{if(!on)return;const r=document.elementFromPoint(x,y);const q=r&&r.closest('.srow');set(q?q.dataset.badge:null)},{passive:true})}
/* ---- picture in the dark band: opens in slices while it drifts */
const pic=$('.band-pic');if(pic&&!calm){const inn=$('.band-in'),N=16;let tick=0;const draw=()=>{tick=0;const r=pic.parentNode.getBoundingClientRect(),h=innerHeight;const p=Math.min(1,Math.max(0,(h-r.top)/(h*.8)));if(r.bottom<-200||r.top>h+400)return;
 const d=(r.top+r.height/2-h/2)/h;if(innerWidth>767)pic.style.transform=`translateY(${(d*-90).toFixed(1)}px)`;
 let s=[];for(let i=0;i<N;i++){const f=Math.min(1,Math.max(0,p*2.1-i/N*1.1)),a=i*100/N,b=a+f*100/N;s.push(`#000 ${a}% ${b.toFixed(2)}%,transparent ${b.toFixed(2)}% ${(a+100/N).toFixed(2)}%`)}
 const m=p>=1?'none':`linear-gradient(${s.join(',')})`;inn.style.webkitMaskImage=m;inn.style.maskImage=m};const q=()=>{if(!tick){tick=1;requestAnimationFrame(draw)}};addEventListener('scroll',q,{passive:true});addEventListener('resize',q);draw()}
/* ---- poster slider */
const box=$('.slides');if(box){const sl=$$('.slide',box),dots=$$('.dots i'),pv=$('.prev'),nx=$('.next'),h=$('.art-c h3'),c=$('.art-c p');let i=0,busy=0;
 const go=n=>{if(n<0||n>=sl.length||n===i||busy)return;const a=sl[i],b=sl[n],d=n>i?1:-1,o={duration:calm?1:700,easing:'cubic-bezier(.77,0,.18,1)',fill:'both'};busy=1;const from=box._dx||0;a.style.transition=b.style.transition='none';
  a.animate([{transform:`translateX(${from}px)`},{transform:`translateX(${-100*d}%)`}],o);b.animate([{transform:`translateX(calc(${100*d}% + ${from}px))`},{transform:'none'}],o).onfinish=()=>{busy=0};
  i=n;dots.forEach((x,k)=>x.classList.toggle('on',k===i));pv.disabled=i===0;nx.disabled=i===sl.length-1;[h,c].forEach(t=>t.animate([{opacity:1},{opacity:0,offset:.45},{opacity:0,offset:.55},{opacity:1}],{duration:calm?1:600}));setTimeout(()=>{h.textContent=b.dataset.t;c.textContent=b.dataset.c},calm?0:300)};
 pv.onclick=()=>go(i-1);nx.onclick=()=>go(i+1);box.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1)});
 let sx=null;box.addEventListener('pointerdown',e=>{sx=e.clientX});addEventListener('pointerup',e=>{if(sx===null)return;const d=e.clientX-sx;sx=null;if(Math.abs(d)>40)go(i+(d<0?1:-1))});addEventListener('pointercancel',()=>sx=null);$$('img',box).forEach(m=>m.draggable=false)}
/* ---- silent previews play only while visible; full film on request */
const vio=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:on})=>{if(on){if(!v.src&&v.dataset.src)v.src=v.dataset.src;if(!calm||v.controls)v.play().catch(()=>{})}else v.pause()}),{threshold:.25});$$('video[data-src]').forEach(v=>vio.observe(v));
$$('[data-film]').forEach(b=>b.onclick=()=>{const v=$('video',b.parentNode);v.src=b.dataset.film;v.muted=false;v.loop=false;v.controls=true;b.parentNode.classList.add('play');v.play().catch(()=>{})});
const hv=$('.hero-v');if(hv){if(calm){hv.removeAttribute('autoplay');hv.pause()}else new IntersectionObserver(e=>e[0].isIntersecting?hv.play().catch(()=>{}):hv.pause()).observe(hv)}
/* ---- questions open and close smoothly */
$$('.faq details').forEach(d=>{const s=$('summary',d),b=$('div',d);s.onclick=e=>{e.preventDefault();const o=!d.classList.contains('open');if(o)d.open=true;d.classList.toggle('open',o);const H=b.scrollHeight;b.animate(o?[{height:0,opacity:0},{height:H+'px',opacity:1}]:[{height:b.offsetHeight+'px',opacity:1},{height:0,opacity:0}],{duration:calm?1:o?520:380,easing:'cubic-bezier(.22,1,.36,1)'}).onfinish=()=>{if(!o)d.open=false}}});
/* ---- notes sign-up: no list exists yet, so it opens a ready-written email */
$$('.news').forEach(f=>f.onsubmit=e=>{e.preventDefault();const i=$('input',f),m=$('.news-msg',f);if(!i.value||!i.checkValidity()){m.textContent='Please check the email address.';i.focus();return}m.textContent='Opening your email app. Press send and you are on the list.';location.href='mailto:hello@onlygoodlab.com?subject=Notes%20from%20the%20Lab&body='+encodeURIComponent('Please add '+i.value+' to the notes list.')});
if(location.hash){const t=$(location.hash);t&&setTimeout(()=>t.scrollIntoView(),400)}
})();
