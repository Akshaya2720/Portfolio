const menu=$('#menu'),drawer=$('#drawer')
menu.onclick=()=>drawer.showModal()
drawer.onclick=e=>{if(e.target.closest('button,a'))drawer.close()}
function track(){
 menu.classList.toggle('visible',scrollY>($('#hero')?.offsetHeight||140)-80)
 $('#progress').style.width=(100*scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+'%'
 all('nav a').forEach(a=>a.classList.toggle('active',a.hash?$(a.hash).getBoundingClientRect().top<=90&&$(a.hash).getBoundingClientRect().bottom>90:a.pathname===location.pathname))
}
addEventListener('scroll',track,{passive:true});track()
if(motion)all('a[href$=".html"]').forEach(a=>a.onclick=e=>{
 if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
 e.preventDefault();let w=document.createElement('div');w.className='wipe';w.textContent=a.querySelector('div')?.firstChild.textContent||a.textContent.split('↗')[0];document.body.append(w);setTimeout(()=>location.href=a.href,210)
})
addEventListener('pageshow',()=>$('.wipe')?.remove())
