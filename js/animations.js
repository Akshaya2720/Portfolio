if(motion&&window.gsap&&window.ScrollTrigger){
 gsap.registerPlugin(ScrollTrigger)
 all('.block h2,.study h3,.duo a,.rail').forEach(el=>gsap.from(el,{y:32,opacity:.25,duration:.75,scrollTrigger:{trigger:el,start:'top 96%',once:true}}))
 if($('.photo'))gsap.from('.photo',{clipPath:'inset(0 0 50% 0)',scrollTrigger:{trigger:'.photo',start:'top 95%',end:'top 50%',scrub:true}})
 if($('.avatar'))gsap.to('.avatar',{yPercent:10,scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}})
 if($('#about .lead')){
 const el=$('#about .lead');el.innerHTML=el.textContent.split(' ').map(w=>'<span>'+w+'</span>').join(' ')
 gsap.from(el.children,{opacity:.25,stagger:.08,scrollTrigger:{trigger:el,start:'top 94%',end:'bottom 65%',scrub:true}})
 }
 if(matchMedia('(pointer:fine)').matches){
 const c=document.createElement('div');c.className='dot';c.hidden=true;document.body.append(c)
 addEventListener('pointermove',e=>{c.hidden=false;c.style.left=e.clientX+'px';c.style.top=e.clientY+'px';c.textContent=e.target.closest('.row')?'View Project':e.target.closest('.photo')?'Open Image':e.target.closest('.rail')?'Scroll':''})
 all('.btn').forEach(a=>{a.onpointermove=e=>{let r=a.getBoundingClientRect();a.style.translate=(e.clientX-r.left-r.width/2)*.06+'px '+(e.clientY-r.top-r.height/2)*.12+'px'};a.onpointerleave=()=>a.style.translate=''})
 }
}
