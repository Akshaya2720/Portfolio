all('.filters button').forEach(b=>b.onclick=()=>{
 all('.filters button').forEach(k=>k.setAttribute('aria-pressed',k===b))
 all('[data-type]').forEach(k=>k.hidden=b.textContent!='All'&&b.textContent!==k.dataset.type)
 if($('.rail'))$('.rail').scrollLeft=0
 window.ScrollTrigger?.refresh()
})
if($('.rail'))for(let n of [-1,1])$(n<0?'.prev':'.next').onclick=()=>$('.rail').scrollBy({left:n*$('.rail div:not([hidden])').offsetWidth,behavior:motion?'smooth':'instant'})
if($('.photo')){
 let photos=all('.photo img'),index=0,d=document.createElement('dialog');d.id='gallery'
 d.innerHTML='<img alt=""><p></p><button>Previous</button><button>Close</button><button>Next</button>';document.body.append(d)
 function display(n){index=(n+photos.length)%photos.length;d.firstChild.src=photos[index].src;d.firstChild.alt=d.children[1].textContent=photos[index].alt}
 photos.forEach((im,i)=>im.parentNode.onclick=()=>{display(i);d.showModal()})
 d.children[2].onclick=()=>display(index-1);d.children[3].onclick=()=>d.close();d.lastChild.onclick=()=>display(index+1)
 d.children[2].hidden=d.lastChild.hidden=photos.length<2
 d.onkeydown=e=>{if(e.key==='ArrowRight')display(index+1);if(e.key==='ArrowLeft')display(index-1)}
}
