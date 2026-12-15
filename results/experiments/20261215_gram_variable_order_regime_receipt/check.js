const run=()=>{
 let state=20261215;
 function rnd(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296;}
 function simulate(){const obs=[];let a=0,b=1,k=-1;for(let i=0;i<2048;i++){if(i%64===0)k=Math.floor(3*rnd());const z= k===0?b:k===1?a:(a^b);const y=z^Number(rnd()<.2);obs.push([k,y]);a=b;b=y;}return obs;}
 function replay(seq,mode){const M=Array.from({length:16},()=>[1,1]),D=[];let a=0,b=1;
  for(let i=0;i<seq.length;i++){const [k,y]=seq[i],r=mode==='pool'?0:mode==='receipt'?k:i>=64?seq[i-64][0]:3;
   const C=M[4*r+2*a+b];const g=k===0?b:k===1?a:(a^b);
   const p=mode==='oracle'?(g?.8:.2):C[1]/(C[0]+C[1]);
   D.push(p);C[y]++;a=b;b=y;
  }return D;}
 const M={};
 for(let batch=0;batch<4;batch++){
  const B=M[batch]={}; const modes=['pool','receipt','lag','oracle'];
  for(const mode of modes)B[mode]={n:0,hits:0,loss:0};
  for(let r=0;r<12;r++){const s=simulate();
   const q=s.map(([k,y],i)=>i>=1200?[((k+1)%3),1-y]:[k,y]);
   for(const mode of modes){const p=replay(s,mode);const z=replay(q,mode);
    if(p.slice(0,1200).some((x,i)=>x!==z[i]))throw Error('future dependence');
    const a=B[mode];for(let i=256;i<s.length;i++){const y=s[i][1];a.n++;a.hits+=Number(Number(p[i]>.5)===y);a.loss-=Math.log(y?p[i]:1-p[i]);}
   }
  }
 }
 return M;
};
console.log(JSON.stringify(run(),null,2));
