      // pembukaan: bingkai pertama sudah menunjukkan tajuk
      tl.fromTo("#tj1",{scale:1.12},{scale:1,duration:.3,ease:"power3.out"},0);
      tl.fromTo("#tj2",{scale:1.06},{scale:1,duration:.3,ease:"power3.out"},.15);
      tl.to("#tajuk",{opacity:0,y:-50,duration:.3,ease:"power2.in"},7.4);
      // ikon tegak seperti buku timbul
      document.querySelectorAll(".pin").forEach((p)=>{ const a=p.firstElementChild;
        gsap.set(a,{xPercent:-50});
        tl.fromTo(a,{scaleY:0,scaleX:.7},{scaleY:1,scaleX:1,duration:.42,ease:"back.out(1.5)"},+p.dataset.m);
        tl.to(a,{scaleY:0,opacity:0,duration:.25,ease:"power2.in"},+p.dataset.h); });
      const nombor=(id,a,b,m,d,akhir)=>{ const o={v:a}, e=document.querySelector(id); tl.to(o,{v:b,duration:d,ease:"power1.inOut",onUpdate:()=>{e.textContent=Math.round(o.v)+akhir}},m); };
      tl.fromTo("#pan",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},20.6); tl.fromTo("#tarif2",{opacity:0},{opacity:1,duration:.15},21.0);
      nombor("#tarif2",25,35,20.85,.95,"%"); nombor("#periuk",0,26,28.25,1.3,"");
      tl.fromTo("#jarum",{rotation:0,svgOrigin:"105 105"},{rotation:720,svgOrigin:"105 105",duration:4.2,ease:"power1.inOut"},35.5);
      tl.to("#gm",{attr:{"stroke-dashoffset":0},duration:1.0,ease:"power2.inOut"},61.1);
      tl.fromTo("#cop",{opacity:0,scale:2,rotation:-14},{opacity:1,scale:1,rotation:-8,duration:.22,ease:"power4.in"},74.3);
      // salji lembut (Kashmir)
      { let s=11; const r=()=>{s=(s*16807)%2147483647;return s/2147483647}; const h=document.getElementById("salji");
        for(let i=0;i<46;i++){ const e=document.createElement("div"); e.className="salju"; const z=6+r()*10; e.style.cssText=`left:${r()*1080}px;top:-20px;width:${z}px;height:${z}px`; h.appendChild(e);
          const m=42.9+r()*3, y=640+r()*520; tl.fromTo(e,{y:380,x:0,opacity:0},{y:y,x:-60+r()*120,duration:6.2,ease:"none"},m); tl.to(e,{opacity:.85,duration:.8},m); tl.to(e,{opacity:0,duration:.5},Math.min(51.7,m+5.6)); } }
      // penutup
      tl.fromTo("#tanya",{opacity:0,y:-60},{opacity:1,y:0,duration:.4,ease:"power3.out"},85.0);
      document.querySelectorAll(".pil").forEach((p,i)=>tl.fromTo(p,{opacity:0,y:50},{opacity:1,y:0,duration:.3,ease:"back.out(1.4)"},85.5+i*.13));
      tl.fromTo("#tanya2",{scale:1},{scale:1.07,duration:.35,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false},89.1);
      // kapsyen ikut suara
      document.querySelectorAll(".ayat").forEach((a)=>{ const m=+a.dataset.m,h=+a.dataset.h;
        tl.fromTo(a,{opacity:0},{opacity:1,duration:.1},m);
        a.querySelectorAll("span").forEach((s)=>{ tl.to(s,{color:s.classList.contains("m")?"#b5482f":"#16324f",duration:.08},+s.dataset.t); });
        if(h<D-.05) tl.set(a,{opacity:0},h); });
      tl.to("#p-my",{"--s":.8,duration:.4,ease:"power2.inOut"},79.2);
