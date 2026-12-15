'use strict';
const moves=[[1,0],[0,1],[-1,0],[0,-1]],swap=[1,0,3,2];
function ok(x){if(!x)throw Error('assertion')}
function parse(a){
 let x=0,y=0,area=0,first=null,n=0;
 for(const j of a){
  if(j===null)continue;
  const [dx,dy]=moves[j];n++;
  area+=x*dy-y*dx;x+=dx;y+=dy;
  if(first===null&&Math.abs(area)>=2)first=[n,Math.sign(area)];
 }
 return {first,area,n,x,y};
}
function* perm(freq,p=[]){
 if(freq.every(x=>x===0)){yield p;return;}
 for(let i=0;i<4;i++)if(freq[i]){
  const nn=freq.slice();nn[i]--;
  yield*perm(nn,[...p,i]);
 }
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function go(){
 const A=[0,1,2,3,1,0,3,2], B=[0,2,1,3,0,2,1,3];
 const pA=parse(A),pB=parse(B);
 ok(pA.area===0&&pB.area===0&&pA.first!==null&&pB.first===null);
 let n=0,zero=0,zeroHit=0,sampleCausal=0,wait=0;
 const first={}, zeroSigns={};
 for(const p of perm([2,2,2,2])){
  const z=parse(p),r=parse(p.map(x=>swap[x]));n++;
  ok(z.x===0&&z.y===0&&r.area===-z.area&&r.n===z.n);
  if(z.first)ok(r.first[0]===z.first[0]&&r.first[1]===-z.first[1]);
  else ok(r.first===null);
  const k=z.first===null?'censored':z.first[0]+':'+z.first[1];
  first[k]=(first[k]??0)+1;
  if(z.area===0){zero++;zeroHit+=Number(z.first!==null);zeroSigns[k]=(zeroSigns[k]??0)+1;}
  for(let i=0;i<=p.length;i++){
   const q=parse(p.slice(0,i));
   ok(eq(q.first,(z.first&&z.first[0]<=i)?z.first:null));sampleCausal++;
   ok(eq(z,parse([...p.slice(0,i),null,...p.slice(i)])));wait++;
  }
 }
 ok(n===2520);return {paths:n,terminal_area_zero:zero,terminal_area_zero_but_first_hit:zeroHit,first_counts:first,zero_path_first_counts:zeroSigns,prefix_mutation_checks:sampleCausal,empty_step_checks:wait,fixture:[pA,pB]};
}

console.log(JSON.stringify(go(),null,2));
