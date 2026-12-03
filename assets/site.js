/* azrin.me */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];

  // loader (once per session)
  const ld=$('.loader');
  if(ld){
    let seen=false; try{seen=sessionStorage.getItem('az-loaded')}catch(e){}
    if(seen){ld.remove()} else {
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

  // text scramble
  const chars='!<>-_\\/[]{}—=+*^?#AZRIN';
  $$('[data-scramble]').forEach(el=>{
    const final=el.textContent; let frame=0; const len=final.length;
    const q=[...final].map((ch,i)=>({ch,start:Math.floor(Math.random()*20),end:Math.floor(Math.random()*20)+20+i}));
    const tick=()=>{let out='',done=0;q.forEach(o=>{if(frame>=o.end){done++;out+=o.ch}else if(frame>=o.start&&o.ch!==' '){out+=chars[Math.floor(Math.random()*chars.length)]}else out+=o.ch});
      el.textContent=out; if(done<len){frame++;requestAnimationFrame(tick)}};
    setTimeout(tick, ld?1500:200);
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

  // live Instagram via Behold feed (optional) — set data-behold="FEED_ID"
  $$('[data-behold]').forEach(async grid=>{
    const id=grid.dataset.behold; if(!id) return;
    try{
      const r=await fetch('https://feeds.behold.so/'+id); const j=await r.json();
      const posts=(j.posts||j).slice(0,9);
      grid.innerHTML=posts.map(p=>{const src=(p.sizes&&p.sizes.medium&&p.sizes.medium.mediaUrl)||p.thumbnailUrl||p.mediaUrl;
        return `<a class="tile" href="${p.permalink}" target="_blank" rel="noopener"><img loading="lazy" src="${src}" alt=""></a>`}).join('');
    }catch(e){/* keep static embeds */}
  });

  // year
  $$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
})();
