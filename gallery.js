const $=q=>document.querySelector(q),canvas=$('canvas'),motion=matchMedia('(prefers-reduced-motion: reduce)')
const titles=['Liquid Orbit','Silk Knot','Cut Stone'],copy=[
'A rippled ring of polished metal. Turn the form to bend the light across its surface.',
'A single strand folds through three openings. Follow it back to the start.',
'Twenty planes catch the light. Turn the stone to trace each sharp edge.'
]
let i=0,tone=0,r,m,c,s,shapes,drag,playing=!motion.matches,previous=0
const finishes=['Chrome','Copper','Cobalt']
const paints=['linear-gradient(145deg,#222,#eee 45%,#555 70%,#eee)','linear-gradient(145deg,#511,#ffa069,#742607)','linear-gradient(145deg,#111137,#506fff,#0e1878)']
finishes.forEach((name,j)=>{
 const btn=document.createElement('button')
 btn.className='sw';btn.title=name;btn.setAttribute('aria-label',name);btn.style.background=paints[j]
 btn.onclick=()=>{tone=j;update()}
 $('footer div').append(btn)
})
function pause(value){
 playing=value
 $('#play').textContent=value?'Ⅱ　Pause':'▷　Play'
}
function update(){
 document.querySelectorAll('.sw').forEach((b,j)=>b.setAttribute('aria-pressed',j===tone))
 if(!r){$('figure img').alt=titles[i]+' in '+finishes[tone];$('figure img').src='images/form'+i+'-'+tone+'.png';return}
 m.material.uniforms.tint.value.set(...[[1,1,1],[1,.53,.31],[.2,.34,1]][tone])
 r.render(s,c)
}
function show(n){
 i=(n+3)%3
 const [a,b]=titles[i].split(' ')
 $('h1').innerHTML=a+'<br> <em>'+b+'</em>'
 $('#num').textContent=i+1;$('p').textContent=copy[i]
 if(r){m.geometry=shapes[i];m.rotation.set(.58,-.55,-.52)}
 else $('figure img').alt=titles[i]
 update()
 if(!motion.matches)$('figure').animate([{opacity:.35,transform:'translateY(12px)'},{opacity:1,transform:'none'}],{duration:350})
}
$('nav button').onclick=()=>show(i-1)
$('nav button:last-child').onclick=()=>show(i+1)
$('#reset').onclick=()=>{tone=0;show(i);pause(false)}
$('#play').onclick=()=>pause(!playing)
motion.onchange=()=>pause(!motion.matches)
function init(){
 r=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true,preserveDrawingBuffer:true})
 s=new THREE.Scene();c=new THREE.PerspectiveCamera(36,1,.1,50)
 const ring=new THREE.TorusGeometry(1.28,.65,96,600)
 const pos=ring.attributes.position
 for(let j=0;j<pos.count;j++){
  const u=Math.atan2(pos.getY(j),pos.getX(j)),v=Math.atan2(pos.getZ(j),Math.hypot(pos.getX(j),pos.getY(j))-1.28)
  const radius=.63+.065*Math.sin(4*u+v)+.014*Math.cos(64*u+3*v)
  const dist=1.28+radius*Math.cos(v)
  pos.setXYZ(j,dist*Math.cos(u),dist*Math.sin(u),radius*Math.sin(v)+.44*Math.cos(3*u))
 }
 ring.computeVertexNormals()
 shapes=[ring,new THREE.TorusKnotGeometry(.99,.36,400,64),new THREE.IcosahedronGeometry(1.85)]
 const mat=new THREE.ShaderMaterial({
 uniforms:{tint:{value:new THREE.Vector3()}},
 vertexShader:'varying vec3 N,P;void main(){N=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(position,1.);P=p.xyz;gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec3 N,P;uniform vec3 tint;
 void main(){
 vec3 v=normalize(P),n=normalize(N),d=reflect(v,n);
 float y=d.y+.25*d.x+.15*sin(d.z*5.);
 float l=.08+.85*smoothstep(-.1,.7,y)+.66*(1.-smoothstep(-.8,-.12,y));
 l*=.23+.77*smoothstep(.02,.19,abs(y-.53));
 l+=.72*exp(-abs(y+.22)*15.)+.5*pow(abs(d.x),16.);
 vec3 col=mix(tint*l,vec3(1.),smoothstep(.85,1.5,l));
 col+=vec3(1.,.27,.055)*smoothstep(.6,.9,d.x)*smoothstep(.0,.7,-y);
 col+=.22*pow(1.+dot(v,n),4.);
 gl_FragColor=vec4(col,1.);}`
 })
 m=new THREE.Mesh(ring,mat);s.add(m)
 function resize(){
 let w=canvas.clientWidth,h=canvas.clientHeight
 c.aspect=w/h;c.position.z=6.9/Math.min(1,c.aspect);c.updateProjectionMatrix()
 r.setPixelRatio(Math.min(devicePixelRatio,1.6));r.setSize(w,h,false);update()
 }
 new ResizeObserver(resize).observe(canvas);resize()
 canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=e;pause(false)}
 canvas.onlostpointercapture=()=>drag=null
 canvas.onpointermove=e=>{if(drag){m.rotation.y+=(e.clientX-drag.clientX)*.012;m.rotation.x+=(e.clientY-drag.clientY)*.012;drag=e;update()}}
 canvas.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();pause(false);m.rotation['Left Right'.includes(e.key.slice(5))?'y':'x']+=['ArrowLeft','ArrowUp'].includes(e.key)?-.16:.16;update()}}
 canvas.addEventListener('webglcontextlost',fallback)
 r.setAnimationLoop(t=>{if(playing){m.rotation.y+=Math.min(50,t-previous)*.00028;update()}previous=t})
}
pause(playing)
function fallback(){
 if(!canvas.isConnected)return
 if(r)r.setAnimationLoop(null)
 r=null;canvas.replaceWith(document.createElement('img'))
 $('#play').hidden=true;$('#play').style.display='none';$('footer>span').textContent='Still view'
}
try{init()}catch(error){console.warn(error);fallback()}
show(0)
const modal=$('dialog')
let resume=false
$('#compare').onclick=()=>{
 resume=playing
 pause(false)
 $('#title').textContent=titles[i]+' / Finishes'
 $('#samples').replaceChildren()
 finishes.forEach((finish,j)=>{
  const button=document.createElement('button')
  const image=new Image()
  image.src='images/form'+i+'-'+j+'.png'
  image.alt=''
  button.append(image,finish)
  button.setAttribute('aria-pressed',tone===j)
  button.onclick=()=>{tone=j;update();modal.close()}
  $('#samples').append(button)
 })
 modal.showModal()
}
$('#close').onclick=()=>modal.close()
modal.onclose=()=>{pause(resume&&!motion.matches);$('#compare').focus()}
