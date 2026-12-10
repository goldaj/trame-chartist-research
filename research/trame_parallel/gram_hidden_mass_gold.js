const step=[[1,0],[0,1],[-1,0],[0,-1],[0,0]];
const turn=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
function chain(c){const out=[];for(const p of c){while(out.length>=2&&turn(out.at(-2),out.at(-1),p)<=0)out.pop();out.push(p);}return out;}
function area(v){
 const c=[...new Map(v.map(p=>[p.join(','),p])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 if(c.length<3)return 0;
 const poly=chain(c).slice(0,-1).concat(chain(c.slice().reverse()).slice(0,-1));
 return Math.abs(poly.reduce((s,[x,y],j)=>{const [u,v]=poly[(j+1)%poly.length];return s+x*v-y*u;},0));
}
function cut(w){
 let u=0,v=0,e=0,p=[[0,0]],seen=new Set(['0,0']),box=[0,0,0,0],out=[0,0,0];
 for(let k=1;k<=w.length;k++){
  const [a,b]=step[w[k-1]];u+=a;v+=b;p.push([u,v]);const f=area(p);
  const x=[Math.min(box[0],u),Math.max(box[1],u),Math.min(box[2],v),Math.max(box[3],v)];
  const bigger=x.some((a,i)=>a!==box[i]);
  if(f<e)throw Error('nested');
  for(let i=0;i<3;i++)if(!out[i]&&[f-e>=2&&!bigger,f>e&&!bigger,!bigger&&!seen.has([u,v].join(','))][i])out[i]=k;
  seen.add([u,v].join(','));e=f;box=x;
 }
 return out;
}
const code=x=>x===0?4:x>0?(x<30?0:1):(-x<30?2:3);
function audit(){
 const alphabet=[-30,-15,15,30],res={n:0,same:0,moved:0,opened:0,closed:0};let witness;
 for(let j=0;j<4**5;j++){
  const w=Array.from({length:5},(_,i)=>alphabet[(j>>(2*i))&3]),a=cut(w.map(code))[0];
  for(let k=0;k<5;k++)for(const g of [-15,15]){
   const v=w.map((q,i)=>q-(i===k?g:0)),b=cut(v.map(code))[0];
   res.n++;if(a===b)res.same++;else if(a&&b){res.moved++;if(!witness)witness={w,k,g,usd:a,gold:b};}else if(b)res.opened++;else res.closed++;
   if(b!==cut(v.map(x=>code(-x)))[0])throw Error("mirror");
  }
 }
 if(res.n!==res.same+res.moved+res.opened+res.closed)throw Error('partition');
 return {...res,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
