const a=[-3,-2,-1,1,2,3],out={n:0,chron:[0,0,0,0],priority:[0,0,0,0],both:[0,0,0,0]};
for(let m=0;m<6**6;m++){
 let j=m;const r=[];
 for(let i=0;i<6;i++){r.push(a[j%6]);j=Math.floor(j/6);}
 const y=Math.sign(r.reduce((s,v)=>s+v,0)),s=r.map(Math.sign),pref=Math.sign(s.reduce((x,v)=>x+v,0));
 const ch=[0,1,2,3,4,5],pr=ch.slice().sort((i,j)=>pref*s[i]-pref*s[j]||i-j);
 function decide(K){
  let l=0,h=0;
  for(let i=0;i<6;i++){
   const k=K.includes(i)?(Math.abs(r[i])===1?[1,1]:[2,3]):[1,3];
   l+=s[i]>0?k[0]:-k[1];h+=s[i]>0?k[1]:-k[0];
  }
  const certificate=l>0?1:h<0?-1:0;
  if(certificate&&certificate!==y)throw Error('wrong');
  return certificate;
 }
 for(let z=0;z<=3;z++){
  const c=decide(ch.slice(0,z)),p=decide(pr.slice(0,z));
  out.chron[z]+=!!c;out.priority[z]+=!!p;out.both[z]+=!!c&&!!p;
 }
 out.n++;
}
console.log(JSON.stringify(out));
