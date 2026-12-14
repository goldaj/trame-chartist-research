const a=[-3,-2,-1,1,2,3], out={n:0,early:{},prefixOnly:{},wrongPrefixOnly:0,unconfirmedPrefixOnly:0,signCheck:0};
for(let m=0;m<6**6;m++){
 let j=m;const r=[];
 for(let i=0;i<6;i++){r.push(a[j%6]);j=Math.floor(j/6);}
 const y=Math.sign(r.reduce((s,v)=>s+v,0));
 let l=0,h=0, stop=0, prefix=0;
 for(let i=0;i<6;i++){
  const v=r[i], k=Math.abs(v)===1?[1,1]:[2,3];
  l+=v>0?k[0]:-k[1];h+=v>0?k[1]:-k[0];
  const remain=3*(5-i), s=l>0?1:h<0?-1:0,c=l>remain?1:h<-remain?-1:0;
  if(s&&!prefix){prefix=i+1;out.wrongPrefixOnly+=s*y<0;out.unconfirmedPrefixOnly+=y===0;}
  if(c&&!stop){stop=i+1;if(c!==y)throw Error('suffix certificate');out.signCheck++;}
 }
 out.early[stop]=(out.early[stop]||0)+1;
 out.prefixOnly[prefix]=(out.prefixOnly[prefix]||0)+1;
 out.n++;
}
console.log(JSON.stringify(out));
