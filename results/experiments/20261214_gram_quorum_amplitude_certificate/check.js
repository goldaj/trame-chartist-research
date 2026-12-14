const a=[-3,-2,-1,1,2,3],out={n:0,vote:[0,0,0],coarse:[0,0,0],level:[0,0,0]};let example=null;
const check=(k,y,x)=>{out[k][0]+=x!==0;out[k][1]+=x*y<0;out[k][2]+=x!==0&&y===0;};
for(let m=0;m<6**6;m++){
 let j=m;const r=[];
 for(let i=0;i<6;i++){r.push(a[j%6]);j=Math.floor(j/6);}
 const y=Math.sign(r.reduce((s,v)=>s+v,0));
 let l=0,h=0,L=0,H=0;
 for(const v of r){
  const k=Math.abs(v)===1?[1,1]:[2,3];
  l+=v>0?1:-3; h+=v>0?3:-1;
  L+=v>0?k[0]:-k[1]; H+=v>0?k[1]:-k[0];
 }
 const votes=[0,2,4].map(z=>Math.sign(r[z]+r[z+1]));
 const s=[-1,1].find(k=>votes.filter(x=>x===k).length>=2)||0;
 const c=l>0?1:h<0?-1:0,g=L>0?1:H<0?-1:0;
 if(c*y<0||g*y<0||(c&&g!==c))throw Error('interval');
 if(!example&&s*y<0)example={inputs:r,votes,net:y,coarse:c,fine:g};
 out.n++;check('vote',y,s);check('coarse',y,c);check('level',y,g);
}
console.log(JSON.stringify({out,example}));
