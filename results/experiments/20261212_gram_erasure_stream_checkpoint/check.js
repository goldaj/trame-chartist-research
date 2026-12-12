const H=3600;
const reps=[[1,0],[0,1],[1,1],[1,-1]];
const fresh=(last=null)=>({v:1,last,n:0,mask:[0,0,0],body:[0,0,0]});
function bit(x,y){
 if(!x&&!y)return 0;
 if(!y)return 1;
 if(!x)return 2;
 return x*y>0?4:8;
}
function two(m){return !!(m&(m-1));}
function push(s,t,p){
 if(!Number.isSafeInteger(t)||t%H||s.last!==null&&t<=s.last)throw Error('horloge');
 if(s.last!==null&&t-s.last!==H)s=fresh(s.last);
 if(p===null)return [fresh(t),null];
 if(!Array.isArray(p)||p.length!==3||p.some(x=>x.length!==2||x.some(y=>![-1,0,1].includes(y))))throw Error('paquet');
 s={v:1,last:t,n:s.n+1,mask:s.mask.map((v,k)=>v|bit(...p[k])),
    body:s.body.map((v,k)=>v+p[k][0])};
 const ok=two(s.mask[0])&&two(s.mask[1]|s.mask[2]);
 if(!ok&&s.n!==8)return [s,null];
 const [b,e,g]=s.body.map(Math.sign);
 return [fresh(t),[t,s.n,b*e,b*g,ok?'close':'expire']];
}
function restore(raw){
 const s=JSON.parse(raw);
 if(s.v!==1||!Number.isInteger(s.n)||s.n<0||s.n>7||
    s.last!==null&&(!Number.isSafeInteger(s.last)||s.last%H)||
    !Array.isArray(s.mask)||s.mask.length!==3||s.mask.some(v=>!Number.isInteger(v)||v<0||v>15)||
    !Array.isArray(s.body)||s.body.length!==3||s.body.some(v=>!Number.isInteger(v)||Math.abs(v)>s.n)
    ||s.n===0&&(s.mask.some(x=>x)||s.body.some(x=>x)))throw Error('snapshot');
 return s;
}
function eq(x,y){if(JSON.stringify(x)!==JSON.stringify(y))throw Error(JSON.stringify([x,y]));}
function rank(v){return v.some((a,i)=>v.slice(0,i).some(b=>a[0]*b[1]!==a[1]*b[0]));}
const rows=m=>reps.filter((r,i)=>m&(1<<i));
let rm=0;
for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++){
 eq(two(a)&&two(b|c),rank(rows(a))&&rank([...rows(b),...rows(c)]));rm++;
}
function batch(P,first){
 let seg=[],out=[];
 P.forEach((p,k)=>{
   const t=first+k*H;
   if(p===null){seg=[];return;}
   seg.push(p);
   const ok=rank(seg.map(a=>a[0]))&&rank(seg.flatMap(a=>[a[1],a[2]]));
   if(ok||seg.length===8){
      const [b,e,g]=[0,1,2].map(j=>Math.sign(seg.reduce((a,x)=>a+x[j][0],0)));
      out.push([t,seg.length,b*e,b*g,ok?'close':'expire']);seg=[];
   }
 });
 return out;
}
function run(P,first,s=fresh()){
 const out=[];
 P.forEach((p,k)=>{let e;[s,e]=push(s,first+k*H,p);if(e)out.push(e);});
 return {s,out};
}
const [a,b,d,f]=reps,z=[0,0];
const A=[a,b,d],B=[b,d,f],C=[d,a,b],N=[z,z,z];
const first=23*H;
eq(run([A,B],first).out.length,1);
eq(run([B],24*H).out.length,0);
const p=run([A],first);
eq(run([B],24*H,restore(JSON.stringify(p.s))).out,run([A,B],first).out);
eq(run([B],25*H,p.s).out,[]);
eq(run(Array(8).fill(N),0).out,[[7*H,8,0,0,'expire']]);
let duplicate=false;try{push(p.s,first,A);}catch{duplicate=true;}eq(duplicate,true);
const alpha=[A,B,C,N,[a,a,a],[f,b,a],null];
let resumes=0,closures=0;
for(let m=0;m<7**5;m++){
 const v=Array.from({length:5},(_,k)=>alpha[Math.floor(m/7**k)%7]);
 const full=run(v,first);
 eq(full.out,batch(v,first));closures+=full.out.length;
 for(let k=0;k<=v.length;k++){
   const p=run(v.slice(0,k),first);
   const q=run(v.slice(k),first+k*H,restore(JSON.stringify(p.s)));
   eq([...p.out,...q.out],full.out);eq(q.s,full.s);resumes++;
 }
}
console.log(JSON.stringify({direction_masks:rm,streams:7**5,resumes,closures}));
