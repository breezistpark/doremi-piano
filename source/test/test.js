const fs=require('fs');
const html=fs.readFileSync(__dirname+'/../app/index.html','utf8');
const code=html.split('/*PITCH-START*/')[1].split('/*PITCH-END*/')[0];
const {detectPitch,toMidi}=new Function(code+';return{detectPitch,toMidi}')();
let ok=0,n=0,fail=[];
let seed=1;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647-.5;
for(const sr of [44100,48000]) for(const m of [48,50,52,53,55,60,62,64,65,67,69,71,72]) for(const noise of [0,0.01,0.03]) for(const h of [[1,.5,.25,.12],[.6,1,.4,.2]]){
  const f=440*2**((m-69)/12),b=new Float32Array(4096);
  for(let i=0;i<b.length;i++){let v=0;h.forEach((a,k)=>v+=a*Math.sin(2*Math.PI*f*(k+1)*i/sr+k));b[i]=v*.12+rnd()*noise*2}
  const r=detectPitch(b,sr);n++;
  if(r.freq&&Math.round(toMidi(r.freq))===m)ok++;else fail.push({sr,m,noise,got:r.freq});
}
console.log(ok+'/'+n);console.log(fail.slice(0,8));
