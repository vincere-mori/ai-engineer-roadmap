const course=JSON.parse(document.getElementById('course').textContent)
const $=s=>document.querySelector(s)
const view=$('#view'),rail=$('input'),play=$('#play')
const choices=[...document.querySelectorAll('.choices button')]
const portrait=matchMedia('(max-width:600px)'),reduced=matchMedia('(prefers-reduced-motion: reduce)')
const paths=['05','06','10']
const ai=true
const en=document.documentElement.lang==='en'
const t=(ru,english)=>en?english:ru
let choice=Math.max(0,paths.indexOf(location.hash.slice(1))),small,items,nodes,seq,edges,stops,duration,elapsed=0,frame,lastPhase,branchTime
const clamp=t=>Math.min(1,Math.max(0,t))
const number=k=>k.toString().padStart(2,'0')

function chapter(item){
  const {key,title,url,box,labels}=item
  const {x,y,r}=nodes[key.slice(0,2)]
  const extra=key.endsWith('-extra'),foot=key==='11',mid=y===(small?307:448)
  const tools=ai&&key.startsWith('05'),other=!ai&&mid&&key!==paths[choice]
  const [left,top,w,h]=box
  const label=(s,pos,size,cls='label',at=x)=>`<text class="${cls}" x="${at}" y="${pos}" font-size="${size}">${s}</text>`
  let body=''
  if(extra){
    const ypos=top===0?(small?47:62):mid?(small?412:556):(small?top+53:805)
    body=label(labels[0][0],ypos,labels[0][1])
  }else{
    const size=foot||small?19:r-4
    const num=`<text x="${x}" y="${y+size*.35}" font-size="${size}">${key}</text>`
    const circle=`cx="${x}" cy="${y}" r="${r}"`
    body=`<circle class="outline" ${circle} stroke-width="${small?2.3:3}"/><g class="num">${num}</g>`
    if(!foot&&!other){
      body+=`<clipPath id="wipe${key}"><rect id="mask${key}" x="${x-r}" y="${y-r}" width="${2*r}" height="${2*r}"/></clipPath>
        <g class="solid" clip-path="url(#wipe${key})"><circle ${circle}/>${num}</g>`
    }
    if(foot)body+=label(labels[0][0],y+(small?7:8),labels[0][1],'label',small?267:613)
    else{
      body+=label(labels[0][0],y+(small?60:mid?70:81),labels[0][1])
      if(labels[1])body+=label(labels[1][0],y+(mid?107:116),labels[1][1],'note')
    }
  }
  return `<a class="mapLink ${extra||foot?'extra':''} ${mid?'mid':''} ${tools?'tools':''} ${other?'other':''}" href="${url}" ${url.startsWith("https:")?'rel="noopener" target="_blank"':""} aria-label="${title}" data-key="${key}"><rect class="touch" x="${left+1.5}" y="${top+1.5}" width="${w-3}" height="${h-3}"/>${body}</a>`
}

// все отрезки начинаются и заканчиваются на окружностях глав
function makeRoute(){
  const line=(d,tool=false)=>{
    const id=edges.length
    edges.push({id,d,tool})
    return id
  }
  const from=n=>`M${n.x+n.r} ${n.y}`
  const top=n=>n.y-n.r
  const last=nodes[ai?'03':'04'],next=nodes[ai?'06':'07']
  const rim=small?467:1125
  function row(a,b,phase){
    for(let i=a;i<b;i++){
      const x=nodes[number(i)],y=nodes[number(i+1)]
      seq.push({legs:[line(from(x)+'H'+(y.x-y.r))],to:[number(i+1)],phase})
    }
  }
  row(1,ai?3:4,'top')
  const out=small?from(last)+'H449Q467 108 467 126':from(last)+'H1080Q1125 137 1125 182'
  {
    // обе половины строятся от одной оси с общими точками разделения и встречи
    const cx=small?240:580,split=small?240:355,meet=small?360:504
    const stem=line(out+(small?'V195Q467 213 449 213H258Q240 213 240 231':'V268Q1125 313 1080 313H615Q580 313 580 348')+'V'+split)
    const fork=[],join=[]
    for(const key of ['04','05']){
      const c=nodes[key],right=key==='05',s=right?-1:1
      const turn=small?21:37,offset=small?10:17
      const y=top(c)-turn
      fork.push(line(`M${cx} ${split}L${cx-offset*s} ${split+offset}Q${cx-(y-split)*s} ${y} ${cx-(y-split+offset)*s} ${y}H${c.x+turn*s}Q${c.x} ${y} ${c.x} ${top(c)}`,right))
      const dy=meet-c.y
      join.push(line(`M${c.x+c.r*s} ${c.y}H${cx-(dy+offset)*s}Q${cx-dy*s} ${c.y} ${cx-(dy-offset)*s} ${c.y+offset}L${cx} ${meet}`,right))
    }
    const tail=line(`M${cx} ${meet}`+(small?'V415Q240 437 218 437H82Q60 437 60 459':'V544Q580 584 540 584H189Q149 584 149 624')+'V'+top(next))
    seq.push({legs:[stem],phase:'split'},{legs:fork,to:['04','05'],down:true,phase:'split'})
    seq.push({legs:join,phase:'both'},{legs:[tail],to:['06'],down:true,phase:'access'})
  }
  row(ai?6:7,9,'finish')
}

function geometry(){
  small=portrait.matches
  items=small?course.mobile:course.desktop
  nodes=Object.fromEntries(items.filter(l=>l.r).map(l=>[l.key,l]))
  seq=[];edges=[];stops=[]
  makeRoute()
  const width=small?480:1160,height=small?(ai?690:744):(ai?900:959)
  const y=small?193:280,h=small?(ai?264:238):327
  const defs=edges.map(({id,d})=>`<path id="edge${id}" d="${d}"/>`).join('')
  const route=edges.map(({id,tool})=>`<use class="guide" href="#edge${id}" stroke-width="${small?2:2.9}"/><use class="ink ${tool?'tools':''}" id="draw${id}" href="#edge${id}" stroke-width="${small?3.6:5}" visibility="hidden"/>`).join('')
  view.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" role="group" aria-label="${ai?'AI Engineer':'ML Engineer'}. ${t('Главы и задания','Chapters and exercises')}">
  <rect width="${width}" height="${height}" fill="var(--paper)"/>
  <rect y="${y}" width="${width}" height="${h}" fill="var(--middle)"/>
  <defs>${defs}</defs>
  <g class="route">${route}</g>
  ${items.map(chapter).join('\n')}
  </svg>`
  for(const e of edges){
    e.length=$('#edge'+e.id).getTotalLength()
    e.el=$('#draw'+e.id)
    e.el.setAttribute('stroke-dasharray',e.length+' '+(e.length+2))
  }
}

function schedule(){
  const pace=small?140:327
  const mark=(name,down,start,span)=>{
    const n=nodes[name]
    const mask=$('#mask'+name)
    stops.push({mask,start,span,down,r:n.r})
  }
  mark('01',false,0,195)
  let time=425
  for(const s of seq){
    const distance=edges[s.legs[0]].length
    if(s.phase==='pick')branchTime=time
    s.start=time
    s.span=1000*distance/pace
    s.slowIn=s.phase!=='access'&&!(s.phase==='split'&&s.to)
    s.slowOut=!!s.to
    s.span+=(s.slowIn?66:0)+(s.slowOut?66:0)
    time+=s.span
    if(s.to){
      const mid=s.phase==='pick'||s.phase==='split'
      const span=small?218:196
      for(const name of s.to)mark(name,s.down,time,span)
      time+=span+(mid?760:180)
    }
  }
  duration=time-180
  rail.max=Math.round(duration*120/1000)
}

function stage(s,now){
  const x=clamp((now-s.start)/s.span)
  const a=s.slowIn?Math.min(.28,132/s.span):0,b=s.slowOut?Math.min(.28,132/s.span):0
  const norm=1-(a+b)/2
  if(x<a)return x*x/(2*a*norm)
  if(x>1-b)return 1-(1-x)*(1-x)/(2*b*norm)
  return (x-a/2)/norm
}
function paint(t){
  elapsed=Math.max(0,Math.min(duration,t))
  let note='top'
  for(const s of seq){
    const x=stage(s,elapsed)
    if(elapsed>=s.start)note=s.phase==='split'?'both':s.phase
    if(s.x===x)continue
    const wasVisible=s.x>0
    s.x=x
    for(const id of s.legs){
      const e=edges[id]
      if(wasVisible!==(x>0))e.el.setAttribute('visibility',x>0?'visible':'hidden')
      e.el.setAttribute('stroke-dashoffset',(1-x)*e.length)
    }
  }
  for(const m of stops){
    const p=clamp((elapsed-m.start)/m.span)
    if(m.p===p)continue
    m.p=p
    m.mask.setAttribute(m.down?'height':'width',2*m.r*p*p*(3-2*p))
  }
  if(elapsed===duration)note='done'
  if(lastPhase!==note){
    $('#hint').innerHTML=course.notes[note]
    lastPhase=note
  }
  rail.value=Math.round(elapsed/duration*rail.max)
}
function pause(){
  cancelAnimationFrame(frame)
  frame=0
  $('#restart').hidden=elapsed===0||elapsed===duration
  play.toggleAttribute('data-paused',true)
  play.textContent=elapsed===duration?t('Повторить','Replay'):elapsed?t('Продолжить','Resume'):t('Запустить','Play')
}
function start(time=0){
  pause();paint(time)
  $('#restart').hidden=false
  play.removeAttribute('data-paused')
  play.textContent=t('Пауза','Pause')
  const origin=performance.now()-elapsed
  function tick(now){
    paint(now-origin)
    if(elapsed>=duration)pause()
    else frame=requestAnimationFrame(tick)
  }
  frame=requestAnimationFrame(tick)
}
function draw(mode='new'){
  const running=!!frame
  const index=seq?.findIndex(s=>elapsed<s.start+s.span)
  const delta=index>=0?elapsed-seq[index].start:0
  const part=delta>0?delta/seq[index].span:delta
  const tail=duration-elapsed
  pause()
  lastPhase=''
  geometry();schedule()
  if(mode==='resize'){
    const s=seq[index]
    const t=s?s.start+(part<0?part:part*s.span):duration-tail
    if(running)start(t)
    else{paint(t);pause()}
  }else if(reduced.matches){paint(duration);pause()}
  else start(mode==='branch'?branchTime:0)
}
rail.oninput=()=>{paint(rail.value/rail.max*duration);pause()}
play.onclick=()=>frame?pause():start(elapsed===duration?0:elapsed)
$('#restart').onclick=()=>start()
$('#zoom').onclick=()=>{
  const large=view.classList.toggle('large')
  $('#zoom').textContent=large?t('Целиком','Fit'):t('Крупнее','Zoom in')
  $('#zoom').setAttribute('aria-pressed',large)
  if(large)view.tabIndex=0
  else{view.removeAttribute('tabindex');view.scrollLeft=0}
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()})
reduced.onchange=()=>{if(reduced.matches){paint(duration);pause()}}
portrait.onchange=()=>draw('resize')
draw()
