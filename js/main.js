const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],motion=!matchMedia('(prefers-reduced-motion:reduce)').matches&&!$('.plain');
$('time').textContent=new Date().getFullYear();
if(motion&&$('#hero')&&!location.hash){
 try{if(!sessionStorage.getItem('intro')){
 sessionStorage.setItem('intro','1');
 let cover=document.createElement('div'),i=0,words=['Hello','Namaste','നമസ്കാരം','Bonjour','Hola','Ciao','AR'];
 cover.id='intro';cover.innerHTML='<span>Hello</span><button>Skip intro ↗</button>';document.body.append(cover);
 const end=()=>{clearInterval(timer);cover.classList.add('gone');setTimeout(()=>cover.remove(),480)};
 const timer=setInterval(()=>{if(++i===words.length)end();else cover.firstChild.textContent=words[i]},202);
 cover.lastChild.onclick=end
 }}catch{}
}
if($('form'))$('form').onsubmit=e=>{
 e.preventDefault();let f=new FormData(e.target);
 location.href=e.target.action+'?subject='+encodeURIComponent('Portfolio enquiry from '+f.get('name'))+'&body='+encodeURIComponent(f.get('message')+'\n\n'+f.get('name')+' · '+f.get('email'))
}
all('.map button').forEach(b=>b.onclick=b.onfocus=b.onmouseenter=()=>{
 let key=b.textContent,rows=all('.row'),matches=rows.filter(r=>r.innerText.toLowerCase().includes(key.toLowerCase())).map(r=>r.querySelector('div').firstChild.textContent)
 const links={Python:'LitLoom, AASHVAS, Mini PACS',Django:'VHSE Connect',MySQL:'Easy Bee, VHSE Connect',Flutter:'VHSE Connect',FastAPI:'VERISUB',PostgreSQL:'VERISUB','Next.js':'VERISUB',NLP:'LitLoom',TensorFlow:'MNIST',OpenRouter:'Easy Bee','Agentic AI':'Coastal Guardian, Desktop Automation','Deep Learning':'MNIST',GitHub:'AASHVAS, ParkXplore, LitLoom',Git:'ParkXplore',SQL:'VERISUB',Docker:'ThanalCare','Computer Vision':'ParkXplore, ARPiano',HTML:'Portfolio',CSS:'Portfolio',JavaScript:'Portfolio, Martian Map'};
 $('.map output').textContent=key+'  /  '+(links[key]||matches.join(', ')||'Study and development toolkit')
})
