const waves=$('#waves')
if(waves){
 let ctx=waves.getContext('2d'),running=false,t=0,last=0
 function paint(ms){
 if(!running)return
 if(motion)requestAnimationFrame(paint)
 if(ms-last<34)return
 last=ms;t+=.009
 let w=waves.clientWidth,h=waves.clientHeight
 if(waves.width!==w||waves.height!==h){waves.width=w;waves.height=h}
 ctx.clearRect(0,0,w,h)
 for(let i=0;i<46;i++){
 ctx.beginPath()
 for(let x=0;x<=w+8;x+=8){
 let y=h*(.78+.09*Math.sin(x/w*7+t+i*.037)+.14*Math.sin(x/w*5-t*.6+i*.017)+.003*i)
 ctx.lineTo(x,y)}
 ctx.strokeStyle=i%3?'#ffffff6b':'#b59adf55';ctx.lineWidth=.9;ctx.stroke()
 }
 for(let i=0;i<90;i++){let x=w*((i*.618)%1),y=h*(.39+(i*.271%1)*.61)+Math.cos(t+i)*16;ctx.beginPath();ctx.arc(x,y,i%5*.48+.5,0,7);ctx.fillStyle=i%4?'#ffffffcf':'#aa89ce88';ctx.fill()}
 }
 new IntersectionObserver(([e])=>{running=e.isIntersecting;if(running)paint(performance.now()+40)}).observe(waves)
}
