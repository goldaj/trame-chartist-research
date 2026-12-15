function run(){
 const x=[-1,0,1], freq=[new Map(),new Map(),new Map(),new Map()], alph=freq.map(()=>new Set());
 const count=(d,k)=>d.set(k,(d.get(k)||0)+1);
 let n=0,div=[0,0],opp=[0,0],zero=[0,0],all=0;
 function codes(a,b,c,aa,bb){
   let d1=aa-a,d2=bb-b;
   return [[a,b,c],[a,b+d1,c+d2],[a,[b,d1],[c,d2]],[a,5*(b+1)+d1+2,5*(c+1)+d2+2]];
 }
 for(const a of x)for(const b of x)for(const c of x)for(const aa of x)for(const bb of x){
   n++;
   const z=codes(a,b,c,aa,bb),A=codes(a,b,-c,aa,-bb);
   for(let j=0;j<4;j++){
     count(freq[j],JSON.stringify(z[j]));
     for(const w of z[j].slice(1))alph[j].add(JSON.stringify(w));
     if(JSON.stringify(z[j].slice(0,2))!==JSON.stringify(A[j].slice(0,2)))throw Error('future');
   }
   const first=[Math.sign(b-a),Math.sign(c-b)], final=[Math.sign(bb-aa),Math.sign(c-bb)];
   all+=first.some((v,i)=>v!==final[i]);
   for(let i=0;i<2;i++)if(first[i]!==final[i]){
      div[i]++;opp[i]+=first[i]*final[i]<0;zero[i]+=first[i]*final[i]===0;
   }
 }
 if(n!==243||freq[2].size!==n||freq[3].size!==n||div.some((d,i)=>d!==opp[i]+zero[i]))throw Error('fixture');
 return {histories:n,first_transition_and_latest_transition:{different:div,strict_opposite:opp,involves_zero:zero,any_different:all},encodings:freq.map((d,i)=>({distinct:d.size,maxAlias:Math.max(...d.values()),reusedAlphabet:alph[i].size}))};
}

console.log(JSON.stringify(run(),null,2));
