function first(w){
 let g=0,e=0,b=0,c=0;const ct=Array(16).fill(0);
 for(let i=1;i<w.length;i++){
  const a=w[i-1],z=w[i];ct[4*a+z]++;
  if(a!==z){const x=Math.min(a,z),y=Math.max(a,z);g^=1<<(4*x+y);}
  let p=0;for(let x=0;x<4;x++)for(let y=x+1;y<4;y++)if(g&(1<<(4*x+y)))p^=(1<<x)|(1<<y);
  if(p!==((1<<w[0])^(1<<z)))throw Error('boundary invariant');
  if(z===w[0]&&!e&&a!==z)e=i;
  if(g!==0&&p===0&&!b)b=i;
  if(z===w[0]&&g!==0&&!c)c=i;
 }
 if(b!==c)throw Error('rewrite');
 return {g,e,b,ct};
}
function audit(){
 const by={};let reads=0,first_nonempty=null,same_transitions=null,first_return_skips=null;
 for(let n=2;n<=9;n++){
  let close=0,skips=0;const seen=new Map();
  for(let i=0;i<4**n;i++){
   const w=Array.from({length:n},(_,j)=>(i>>(2*(n-j-1)))&3),r=first(w);reads++;
   if(r.b){close++;if(!first_nonempty)first_nonempty={w,close:r.b};}
   if(r.e&&r.b>r.e){skips++;if(!first_return_skips)first_return_skips={w,plain:r.e,close:r.b};}
   const key=JSON.stringify([w[0],w[n-1],r.ct]);const old=seen.get(key);
   if(old&&old.b!==r.b&&!same_transitions)same_transitions={a:old.w,a_close:old.b,b:w,b_close:r.b,directed:r.ct};
   if(!old)seen.set(key,{w,b:r.b});
  }
  by[n]={close,skips};
 }
 if(first_nonempty.close!==3||!same_transitions||!first_return_skips)throw Error('fixtures');
 return {reads,by,first_nonempty,first_return_skips,same_transitions};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
