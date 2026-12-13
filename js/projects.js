const lab=$('#lab canvas'),modes=all('[data-mode]'),PI=Math.PI
function select(i){
 if(motion&&lab.dataset.scene!==modes[i].dataset.mode){
 let snapshot=document.createElement('canvas');snapshot.width=900;snapshot.height=480;snapshot.getContext('2d').drawImage(lab,0,0)
 lab.previous=snapshot;lab.change=performance.now()
 }
 lab.dataset.scene=modes[i].dataset.mode;modes.forEach((b,k)=>b.classList.toggle('active',k===i));render(lab,lab.t||0)}
if(lab){
 lab.onpointermove=e=>{const r=lab.getBoundingClientRect();lab.dx=(e.clientX-r.left)/r.width-.5;lab.dy=(e.clientY-r.top)/r.height-.5}
 select(0);modes.forEach((b,i)=>b.onclick=()=>{lab.manual=true;select(i)})
 if(motion)addEventListener('scroll',()=>{let y=lab.getBoundingClientRect().top;if(!lab.manual&&y<innerHeight&&y>-lab.clientHeight)select(Math.max(0,Math.min(6,Math.floor(7*(1-y/innerHeight)))))},{passive:true})
}
function render(c,t){
 let g=c.getContext('2d'),k=c.dataset.scene,s=Math.sin(t),ink='#30263e',purple='#7654b4',white='#fffc';
 function box(x,y,w,h,col=white,r=10){g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
 function dot(x,y,r,col=ink){g.beginPath();g.arc(x,y,r,0,2*PI);g.fillStyle=col;g.fill()}
 function line(x,y,a,b,col=purple,width=2){g.beginPath();g.strokeStyle=col;g.lineWidth=width;g.moveTo(x,y);g.lineTo(a,b);g.stroke()}
 function txt(v,x,y,size=22,col=ink){g.font='600 '+size+'px Manrope, sans-serif';g.fillStyle=col;g.textAlign='center';g.fillText(v,x,y)}
 g.clearRect(0,0,900,480)
 if(k==='net'||k==='er-nerf'){
 let pts=Array.from({length:42},(_,i)=>[450+Math.cos(i*2.4+t*.1)*Math.sqrt(i)*48,216+Math.sin(i*2.4+t*.1)*Math.sqrt(i)*28])
 if(k==='er-nerf')pts=pts.map(([x,y],i)=>[450+125*Math.sin(i*2.4)*Math.cos(t*.2)+30*Math.cos(i),205+155*Math.cos(i*2.4)])
 if(k==='net')pts=pts.map(([x,y],i)=>[x+(c.dx||0)*Math.cos(i)*145,y+(c.dy||0)*Math.sin(i)*110])
 pts.forEach(([x,y],i)=>{pts.slice(i+1).forEach(([a,b])=>{if(Math.hypot(a-x,b-y)<155)line(x,y,a,b,'#7654b449')});dot(x,y,6+3*Math.cos(t+i),purple)})
 if(k==='er-nerf')txt('Speech   →   Retrieval   →   LLM   →   Voice   →   ER-NeRF',450,444)
 }else if(k==='ar'){txt('AR',450,325,230,purple)}
 else if(k==='aashvas'){
 for(let i=0;i<120;i++){
 let v=(12+116*Math.abs(Math.sin(i*.074+t)*Math.cos(i*.23)))*(.7+.3*Math.cos(i*4+t))
 if(s<0)box(90+i*6,208-v,4,2*v,'#39634d')
 else for(let j=0;j<28;j++)box(90+i*6,328-j*9,5,8,'rgba(40,83,65,'+(.09+v/130*Math.abs(Math.sin(j*.26+i*.07+t)))+')')
 }txt(s<0?'Joint audio    /    Waveform':'Spectrogram   →   RMS + entropy   →   Class A (example)',450,414)
 }else if(k==='parkxplore'){
 box(80,50,740,380,'#585e59')
 for(let i=0;i<10;i++){let x=105+i%5*140,y=i<5?70:264;let free=i===2||i===6||(i===8&&s>0)
 box(x,y,128,146,free?'#b6dfae':'#929994',2)
 if(free)txt('Free',x+64,y+80);else{box(x+28,y+8,72,130,i%2?'#e0dfee':'#e7cabe',20);box(x+35,y+36,58,72,'#464354');box(x+33,y+53,62,40,white);g.strokeStyle='#d8fa94';g.strokeRect(x+21,y+4,86,138)}}
 }else if(['mini-pacs','t-scanner'].includes(k)){
 box(120,34,660,412,ink);for(let i=0;i<23;i++){g.beginPath();g.ellipse(450+Math.sin(i+t)*7,232,145-i*5+s*13,172-i*6+s*16,0,0,7);g.fillStyle=i%3?'#cec9d640':'#30263e65';g.fill()}
 line(210,230+s*150,690,230+s*150,'#d6b9ff');txt('Slice '+Math.round(32+30*s),205,84,20,white)
 if(k==='t-scanner'){g.strokeStyle='#fc9';g.strokeRect(460,160,83,75)}
 }else if(k==='martian-map'){
 let grad=g.createRadialGradient(365,123,15,460,215,205);grad.addColorStop(0,'#ffc396');grad.addColorStop(.7,'#bd5936');grad.addColorStop(1,'#532334');dot(450,240,197,grad)
 for(let i=0;i<1300;i++){let a=i*32.51+t*.22,b=Math.sin(i*1.1)*1.5;if(Math.cos(a)<0)continue;let x=450+183*Math.sin(a)*Math.cos(b),y=240+183*Math.sin(b);dot(x,y,3+i%11,i%2?'#58182318':'#ffdba620');if(i%173===0)dot(x,y,6+s,white)}
 }else if(k==='litloom'){
 for(let i=0;i<4;i++){let y=133+i*78;if(i===Math.floor(t%4))box(142,y-43,615,62);txt(['After rain, the leaves hold light','A river stirs beneath the hill','The first small stars arrive at night','The garden gates are standing still'][i],450,y,29);txt(i%2?'B':'A',782,y,24,purple)}
 }else if(k==='wanderlore'){
 let progress=c.closest('.study')?Math.min(1,Math.max(0,(innerHeight-c.closest('.study').getBoundingClientRect().top)/c.closest('.study').offsetHeight)):t%4/4
 for(let i=0;i<640;i++)dot(130+i,238+73*Math.sin(i*.017),4,i<640*progress?purple:white)
 for(let i=0;i<5;i++)dot(130+i*160,238+73*Math.sin(i*2.72),14)
 txt('Fort Kochi',135,186);txt('Mattancherry',742,120)
 }else{
 const steps={complyra:['Evidence inbox','Collect files','Assign reviewer','Verify evidence'],verisub:['Subscriptions','Active plans','Upcoming renewals','Billing review'],thanalcare:['Care request','Hospital visit','Find a helper','Update family'],'vhse-connect':['Attendance','Teacher entry','Student record','Parent update'],trustlens:['Safety review','Screenshot','Voice sample','URL review'],jarvis:['Task preview','Voice input','Plan action','Open application'],'easy-bee':['Easy Bee','Spoken question','Find lesson','Read aloud'],'coastal-guardian':['Risk review','Marine observations','Weather data','Response options']}[k]
 if(!steps)return
 let w=['thanalcare','vhse-connect'].includes(k)?310:590,x=450-w/2
 box(x,28,w,424,white,26);txt(steps[0],450,95,30)
 steps.slice(1).forEach((v,i)=>{let y=135+i*93;box(x+24,y,w-48,72,i===Math.floor(t%3)?'#dbcaf9':'#edeaf2');txt(v,450,y+44,22);dot(x+48,y+36,7,i<=Math.floor(t%3)?purple:'#bbb')})
 }}
const io=new IntersectionObserver(entries=>entries.forEach(e=>{e.target.onScreen=e.isIntersecting;if(e.isIntersecting)render(e.target,e.target.t||0)}))
all('.scene').forEach(c=>{io.observe(c);c.t=0})
let lastFrame=0
function loop(ms){
 requestAnimationFrame(loop);if(ms-lastFrame<40)return;lastFrame=ms
 for(let c of all('.scene'))if(c.onScreen){c.t+=.038*(c===lab?Number($('#lab input').value):1);render(c,c.t)
 if(c.previous){
 const a=Math.min(1,(performance.now()-c.change)/650),ctx=c.getContext('2d')
 ctx.save();ctx.globalAlpha=1-a;ctx.drawImage(c.previous,0,0);ctx.restore()
 for(let i=0;i<84;i++){
 const x=i*10+34,y=235+Math.sin(i*.2+c.t)*100
 ctx.fillStyle='rgba(118,84,180,'+Math.sin(Math.PI*a)*.75+')'
 ctx.beginPath();ctx.arc(x,y*(1-a)+a*(95+i%7*46),4,0,7);ctx.fill()
 }
 if(a===1)c.previous=null
 }
 }
}
if(motion)requestAnimationFrame(loop)
