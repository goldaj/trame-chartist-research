const A=[-2,-1,1,2],terminal=["EXC","ALT","BOTH"];
function step(k,d){
 if(terminal.includes(k))return k;
 const [n,a,s]=k.split(",").map(Number),ns=d>0?1:-1;
 const e=Math.abs(n+d)>=4,b=a+Number(s*ns===-1)>=3;
 return e&&b?"BOTH":e?"EXC":b?"ALT":[n+d,a+Number(s*ns===-1),ns].join(",");
}
function evidence(k,t){
 let cur=new Map([[k,1]]);
 for(let i=0;i<t;i++){
  const m=new Map();
  for(let [k,n] of cur)for(let d of A){const w=step(k,d);m.set(w,(m.get(w)??0)+n);}
  cur=m;
 }
 const [exc,alt,tie]=terminal.map(k=>cur.get(k)??0);
 return[exc,alt,tie,4**t-exc-alt-tie];
}
function audit(){
 const states=new Set(["0,0,0"]);let n;
 do{n=states.size;for(let k of [...states])for(let d of A){const z=step(k,d);if(!terminal.includes(z))states.add(z);}}while(states.size!==n);
 const reachable=new Set();
 let current=new Set(["0,0,0"]);
 for(let n=1;n<9;n++){
  current=new Set([...current].flatMap(k=>A.map(d=>step(k,d))).filter(k=>!terminal.includes(k)));
  if(n>=2)for(let k of current)reachable.add(k);
 }
 const j={all_nonterminal:states.size,reachable_after_first_2_to_8:[...reachable].length,config:{}};
 for(const t of [1,2,3,4]){
  const id={weak:[],strict:[],only_if_ties_ignored:[],coexists:0,has_tie:0};
  for(let k of reachable){
   const [e,a,b,n]=evidence(k,t);
   if(e&&a)id.coexists++;
   if(b)id.has_tie++;
   if(Boolean(e)!==Boolean(a)){
    if(!b){id.weak.push(k);if(!n)id.strict.push(k);}
    else id.only_if_ties_ignored.push(k);
   }
  }
  j.config[t]=id;
 }
 return j;
}
console.log(JSON.stringify(audit(),null,2));