function cuts(w){
 let agreed=false,k=0,r=0,a=0,f=0,stale_mask=0;
 for(let i=0;i<w.length;i++){
  const start=Math.max(0,i-2),t=w.slice(start,i+1);
  const pairs=[3,5,6].every(p=>t.some(x=>(x&p)===p));
  const all=t.some(x=>x===7),union=t.reduce((p,x)=>p|x,0);
  const carried=t.some((x,j)=>j>0&&(x|t[j-1])===7);
  const ahead=w.slice(0,i+1).includes(7);
  if(i>=2&&!k&&agreed&&pairs&&!all){k=i+1;stale_mask=+carried;}
  if(i>=2&&!r&&agreed&&union===7&&!all)r=i+1;
  if(i>=2&&!a&&agreed&&pairs&&!carried&&!all)a=i+1;
  if(i>=2&&!f&&agreed&&pairs&&!all&&(w[i]!==0))f=i+1;
  agreed=agreed||ahead;
 }
 return [k,r,a,f,stale_mask];
}
function sweep(){
 const words=8**6, counts={words,main:0,carry_masked:0,union:0,strict_carry:0,last_present:0,main_vs_union:0},first={},example={};
 for(let a=0;a<words;a++){
  const w=Array.from({length:6},(_,i)=>(a>>(3*i))&7);
  const [k,r,x,f,s]=cuts(w);
  if(k){counts.main++;first[k]=(first[k]??0)+1;counts.carry_masked+=s;}
  if(r)counts.union++;
  if(x)counts.strict_carry++;
  if(f)counts.last_present++;
  if(k!==r){counts.main_vs_union++;if(r&&!k)example.union_only??=w;}
  if(k&&s)example.carry??=w;
 }
 return {counts,first,example};
}
console.log(JSON.stringify(sweep(),null,2));