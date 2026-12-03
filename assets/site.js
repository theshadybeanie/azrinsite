/* azrin.me */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];

  // loader (once per session)
  const ld=$('.loader'); let loaderShown=false;
  if(ld){
    let seen=false; try{seen=sessionStorage.getItem('az-loaded')}catch(e){}
    if(seen){ld.remove()} else { loaderShown=true;
      const c=$('.count',ld), bar=$('.bar i',ld); let n=0;
      const t=setInterval(()=>{n=Math.min(100,n+Math.ceil(Math.random()*9));c.textContent=String(n).padStart(3,'0');bar.style.width=n+'%';
        if(n>=100){clearInterval(t);setTimeout(()=>{ld.classList.add('done');try{sessionStorage.setItem('az-loaded',1)}catch(e){}setTimeout(()=>ld.remove(),1200)},250)}},55);
    }
  }

  // mobile menu
  const mb=$('.menu-btn');
  if(mb) mb.addEventListener('click',()=>{document.body.classList.toggle('menu-open');mb.textContent=document.body.classList.contains('menu-open')?'Close':'Menu'});
  $$('.nav a').forEach(a=>a.addEventListener('click',()=>{document.body.classList.remove('menu-open');if(mb)mb.textContent='Menu'}));


  // header: hide on scroll down, show on scroll up
  const hdr=$('.hdr');
  if(hdr){
    let lastY=window.scrollY, ticking=false;
    const onScroll=()=>{
      const y=window.scrollY, dy=y-lastY;
      hdr.classList.toggle('solid', y>=80);
      if(document.body.classList.contains('menu-open')||y<80) hdr.classList.remove('hide');
      else if(dy>6) hdr.classList.add('hide');
      else if(dy<-6) hdr.classList.remove('hide');
      if(Math.abs(dy)>6) lastY=y;
      ticking=false;
    };
    window.addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});
    hdr.addEventListener('focusin',()=>hdr.classList.remove('hide'));
  }

  // text decode: clean left-to-right reveal, fixed letter widths, letters only
  const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  $$('[data-scramble]').forEach((el,k)=>{
    if(reduce) return;
    const final=el.textContent, pool='abcdefghijklmnopqrstuvwxyz';
    el.textContent='';
    // keep each word together so lines only ever break between words
    const spans=[];
    final.split(/(\s+)/).forEach(part=>{
      if(!part) return;
      if(/^\s+$/.test(part)){el.appendChild(document.createTextNode(part));return}
      const w=document.createElement('span');w.className='wd';el.appendChild(w);
      [...part].forEach(ch=>{const sp=document.createElement('span');sp.className='ch';sp.textContent=ch;w.appendChild(sp);spans.push(sp)});
    });
    spans.forEach(sp=>{if(sp.textContent.trim()){sp.style.width=sp.getBoundingClientRect().width+'px'}});
    const letters=spans.filter(sp=>sp.textContent.trim());
    letters.forEach(sp=>{sp.dataset.f=sp.textContent;sp.classList.add('wait')});
    const delay=(loaderShown?1450:200)+k*260, stagger=38, flips=4, tick=45;
    letters.forEach((sp,i)=>{
      setTimeout(()=>{
        sp.classList.remove('wait');if(!/[a-z]/i.test(sp.dataset.f)) return;sp.classList.add('flip');let n=0;
        const up=sp.dataset.f===sp.dataset.f.toUpperCase();
        const iv=setInterval(()=>{
          if(n++>=flips){clearInterval(iv);sp.textContent=sp.dataset.f;sp.classList.remove('flip');return}
          const c=pool[Math.floor(Math.random()*pool.length)];sp.textContent=up?c.toUpperCase():c;
        },tick);
      },delay+i*stagger);
    });
  });

  // reveal
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  $$('.rv').forEach(el=>io.observe(el));

  // hover video on cards
  $$('.card video[data-src]').forEach(v=>{
    const card=v.closest('.card');
    card.addEventListener('mouseenter',()=>{if(!v.src){v.src=v.dataset.src;v.addEventListener('canplay',()=>v.classList.add('ready'),{once:true})}v.play().catch(()=>{})});
    card.addEventListener('mouseleave',()=>v.pause());
  });

  // lazy autoplay for in-page loops
  const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}),{rootMargin:'200px'});
  $$('video.loop').forEach(v=>vio.observe(v));

  // lite youtube
  $$('[data-yt]').forEach(el=>el.addEventListener('click',()=>{
    el.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${el.dataset.yt}?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen title="Showreel"></iframe>`;
  },{once:true}));

  // filters
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{
    $$('.filters button').forEach(x=>x.classList.toggle('on',x===b));
    const f=b.dataset.f; $$('[data-cat]').forEach(c=>c.classList.toggle('hide',f!=='all'&&c.dataset.cat!==f));
  }));

  // lightbox
  const lb=$('.lb');
  if(lb){
    $$('.gallery img').forEach(img=>img.parentElement.addEventListener('click',()=>{lb.innerHTML='<span class="x mono">Close ✕</span><img src="'+img.src+'" alt="">';lb.classList.add('on')}));
    lb.addEventListener('click',()=>lb.classList.remove('on'));
    document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('on')});
  }

  // live Instagram via Behold feed (optional): set data-behold="FEED_ID"
  $$('[data-behold]').forEach(async grid=>{
    const id=grid.dataset.behold; if(!id) return;
    try{
      const r=await fetch('https://feeds.behold.so/'+id); const j=await r.json();
      const posts=(j.posts||j).slice(0,9);
      grid.innerHTML=posts.map(p=>{const src=(p.sizes&&p.sizes.medium&&p.sizes.medium.mediaUrl)||p.thumbnailUrl||p.mediaUrl;
        return `<a class="tile" href="${p.permalink}" target="_blank" rel="noopener"><img loading="lazy" src="${src}" alt=""></a>`}).join('');
    }catch(e){/* keep static embeds */}
  });

  // archive: show a preview, expand on demand
  $$('.archive-toggle').forEach(btn=>btn.addEventListener('click',()=>{
    const a=$('.archive'); const open=a.classList.toggle('collapsed')===false;
    btn.textContent=open?btn.dataset.less:btn.dataset.more;
    if(open) a.querySelectorAll('.rv:not(.in)').forEach(el=>el.classList.add('in'));
  }));

  // count-up on the home stats: starts when the row scrolls into view, ends on the real number
  const cnts=$$('.cnt[data-to]');
  if(cnts.length && !window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    const run=el=>{
      const to=parseFloat(el.dataset.to), dec=(el.dataset.to.split('.')[1]||'').length, dur=1600, t0=performance.now();
      const step=now=>{
        const k=Math.min(1,(now-t0)/dur), e=1-Math.pow(1-k,4);
        el.textContent=(to*e).toFixed(dec);
        if(k<1) requestAnimationFrame(step); else el.textContent=el.dataset.to;
      };
      requestAnimationFrame(step);
    };
    cnts.forEach(el=>el.textContent=(0).toFixed((el.dataset.to.split('.')[1]||'').length));
    const cio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){run(e.target);cio.unobserve(e.target)}}),{threshold:.6});
    cnts.forEach(el=>cio.observe(el));
  }

  // logo strip: drifts on its own, and can be dragged with a mouse or swiped on touch
  const mq=$('.clients .marquee');
  if(mq){
    const sc=document.createElement('div'); sc.className='mq-scroll';
    mq.parentNode.insertBefore(sc,mq); sc.appendChild(mq);
    const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let half=0, pos=1, last=performance.now(), hold=0, hovering=false, drag=null, lastSet=-99;
    const measure=()=>{half=mq.scrollWidth/2};
    const wrap=()=>{ if(half>0){ if(pos>=half) pos-=half; else if(pos<1) pos+=half; } };
    const apply=()=>{ sc.scrollLeft=pos; lastSet=sc.scrollLeft; };
    const pause=ms=>{hold=performance.now()+ms};
    measure(); window.addEventListener('resize',measure);
    window.addEventListener('load',()=>{measure();apply()});
    const tick=now=>{
      const dt=Math.min(64,now-last); last=now;
      if(!reduce && !drag && !hovering && now>hold && half>0){ pos+=dt*(half/45000); wrap(); apply(); }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    // touch swipes and trackpad scrolls: follow the native scroll position and keep looping
    sc.addEventListener('scroll',()=>{ if(drag || Math.abs(sc.scrollLeft-lastSet)<=1) return; pos=sc.scrollLeft; const before=pos; wrap(); if(pos!==before) apply(); else lastSet=sc.scrollLeft; pause(1500); },{passive:true});
    // mouse drag with a little momentum
    sc.addEventListener('pointerdown',e=>{ if(e.pointerType!=='mouse'||e.button!==0) return; drag={x:e.clientX,p:pos,v:0,t:performance.now()}; sc.classList.add('dragging'); sc.setPointerCapture(e.pointerId); });
    sc.addEventListener('pointermove',e=>{ if(!drag) return; const now=performance.now(), np=drag.p-(e.clientX-drag.x); drag.v=(np-pos)/Math.max(1,now-drag.t); drag.t=now; pos=np; wrap(); if(pos!==np){drag.p+=pos-np} apply(); });
    const end=()=>{ if(!drag) return; let v=drag.v*10; drag=null; sc.classList.remove('dragging'); pause(1500);
      const glide=()=>{ if(Math.abs(v)<.3) return; pos+=v; v*=.92; wrap(); apply(); requestAnimationFrame(glide); }; glide(); };
    sc.addEventListener('pointerup',end); sc.addEventListener('pointercancel',end);
    sc.addEventListener('mouseenter',()=>hovering=true); sc.addEventListener('mouseleave',()=>{hovering=false});
  }

  // logo strip: a few brands light up in their own colour on hover (the rest go white via CSS)
  const BRAND_HOVER={'Deutsche Telekom':'#E20074','Deutsche Bahn':'#EC0016','Uber Eats':'#06C167','Petronas':'#00A19C','Twitch':'#9146FF','IBM':'#1F70C1'};
  const tintCache={};
  $$('.marquee .logo-item img').forEach(img=>{
    const col=BRAND_HOVER[img.alt]; if(!col) return;
    const item=img.closest('.logo-item'), orig=img.getAttribute('src');
    const getTint=()=>tintCache[orig]||(tintCache[orig]=fetch(orig).then(r=>r.text()).then(t=>{
      t=t.replace(/\sfill="[^"]*"/g,'').replace(/fill:[^;"]+;?/g,'').replace(/<svg\b/,'<svg fill="'+col+'"');
      return URL.createObjectURL(new Blob([t],{type:'image/svg+xml'}));
    }).catch(()=>null));
    getTint();
    item.addEventListener('mouseenter',()=>getTint().then(u=>{ if(!u||!item.matches(':hover')) return; img.src=u; img.style.filter='none'; img.style.opacity='1'; }));
    item.addEventListener('mouseleave',()=>{ img.src=orig; img.style.filter=''; img.style.opacity=''; });
  });

  // year
  // footer year: always the current year
  $$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
})();
