function det(c){return c[0]*c[3]-c[1]*c[2]}
function st(c,which){const d=det(c),n=c.reduce((a,b)=>a+b,0);return d && (which==='simple'||(which==='strict'?Math.abs(d)>n:Math.abs(d)>=n))?Math.sign(d):0}
function min(which,max){
 let best=null;
 for(let n=1;n<=max;n++)for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)for(let c=0;c<=n-a-b;c++){
  const ini=[a,b,c,n-a-b-c];if(st(ini,which)!==-1)continue;
  for(let k=1;n+k<=max&&(!best||n+k<best.total);k++)for(let da=0;da<=k;da++){
    const end=[ini[0]+da,ini[1],ini[2],ini[3]+k-da];
    if(st(end,which)===1)best={total:n+k,ini,end,d:[det(ini),det(end)]};
  }
 }
 return best;
}
function dp(which,len){
 let q=new Map([['0,0,0,0,0,0',1]]);
 for(let n=0;n<len;n++){
  let b=new Map();
  for(let [k,v] of q){
   let [a,e,f,d,last,hit]=k.split(',').map(Number);
   for(let j=0;j<4;j++){
    let c=[a,e,f,d];c[j]++;let u=st(c,which),k2=[...c,u||last,Number(Boolean(hit||u*last<0))].join(',');
    b.set(k2,(b.get(k2)||0)+v);
   }
  }
  q=b;
 }
 let num=0,all=0;
 for(let [k,v] of q){all+=v;if(k.endsWith(',1'))num+=v;}
 if(all!==4**len)throw Error('mass');
 return num;
}
function brute(which,len){
 let num=0;
 function step(c,n,last,hit){
  if(!n){num+=+hit;return;}
  for(let i=0;i<4;i++){let b=c.slice();b[i]++;let u=st(b,which);step(b,n-1,u||last,hit||u*last<0);}
 }
 step([0,0,0,0],len,0,false);return num;
}
function main(){
 let out={};
 for(let w of ['simple','loose','strict']){
  if(dp(w,7)!==brute(w,7))throw Error('brute');
  let n17=dp(w,17);out[w]={min:min(w,32),n17,total:4**17,pct:100*n17/4**17};
 }
 return out;
}
console.log(JSON.stringify(main(),null,2));
