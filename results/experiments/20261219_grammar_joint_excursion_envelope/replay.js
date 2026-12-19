function replay(){
 const p=[-1,0,1], two=p.flatMap(a=>p.map(b=>[a,b])), four=two.flatMap(a=>two.map(b=>a.concat(b)));
 const shape=a=>{let s=0,l=0,h=0;for(const x of a){s+=x;l=Math.min(l,s);h=Math.max(h,s);}return [s,l,h];};
 const compatible=(candidate,path,mask)=>candidate.every((x,i)=>(mask>>i)&1||x===path[i]);
 const uniq=x=>[...new Map(x.map(v=>[String(v),v])).values()];
 const naive=t=>uniq(t.map(v=>[v[0]])).flatMap(([s])=>uniq(t.map(v=>v.slice(1))).map(([l,h])=>[s,l,h]));
 const join=(a,b,s)=>uniq(a.flatMap(([x,l,h])=>b.filter(v=>x+v[0]===s).map(([,u,w])=>[Math.min(l,x+u),Math.max(h,x+w)]))).map(String).sort();
 let out={cases:0,jointDiff:0,naiveDiff:0,added:0,excluded:0,example:null};
 for(const path of four)for(let mask=0;mask<16;mask++){
   const s=shape(path)[0];
   const exact=uniq(four.filter(q=>compatible(q,path,mask)&&shape(q)[0]===s).map(q=>shape(q).slice(1))).map(String).sort();
   const a=uniq(two.filter(q=>compatible(q,path.slice(0,2),mask&3)).map(shape));
   const b=uniq(two.filter(q=>compatible(q,path.slice(2),mask>>2)).map(shape));
   const j=join(a,b,s), n=join(naive(a),naive(b),s);
   out.cases++;out.jointDiff+=String(j)!==String(exact);out.naiveDiff+=String(n)!==String(exact);
   const add=n.filter(q=>!exact.includes(q)), del=exact.filter(q=>!n.includes(q));
   out.added+=add.length;out.excluded+=del.length;
   if(add.length&&!out.example)out.example={path,mask,total:s,exact,added:add};
 }
 return out;
}
console.log(JSON.stringify(replay(),null,2));
