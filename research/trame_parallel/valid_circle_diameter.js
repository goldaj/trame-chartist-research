/* Independent support-class test and checking same-radius pivots. */
function diameter(p){
  let d=0,pairs=[];
  for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
    const [a,b]=p[i],[c,e]=p[j],q=(a-c)**2+(b-e)**2;
    if(q>d){d=q;pairs=[[a,b,c,e]];}
    else if(q===d)pairs.push([a,b,c,e]);
  }
  if(!d)return 1;
  const n=pairs.filter(([a,b,c,e])=>p.every(([x,y])=>(x-a)*(x-c)+(y-b)*(y-e)<=0)).length;
  if(n>0&&n!==pairs.length)throw Error("farthest pair asymmetry");
  return n?2:3;
}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%3)-1;};
  const c={words:4096,prefixes:0,firsts:0,other_transitions:0,unchanged_at_first:0,unchanged_at_other:0};
  let witness=null;
  for(let i=0;i<c.words;i++){
    const p=[[0,0]];
    let last=fixture.circle(p),first=0;
    for(let j=1;j<=8;j++){
      const [x,y]=p.at(-1);p.push([x+rand(),y+rand()]);
      const now=fixture.circle(p),k=diameter(p);c.prefixes++;
      if(now.k!==k)throw Error("support mismatch");
      if(last.k===3&&k===2){
        const equal=last.r*now.v===now.r*last.v;
        if(!first){first=j;c.firsts++;c.unchanged_at_first+=equal;}
        else{c.other_transitions++;c.unchanged_at_other+=equal;}
        if(equal&&!witness)witness=p.slice();
      }
      last=now;
    }
  }
  if(!witness||c.firsts!==872)throw Error("missing historical synthetic witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined"){
  const fs=require("fs"),path=require("path");
  const source=fs.readFileSync(path.join(__dirname,"gram_circle_pivot.js"),"utf8");
  globalThis.fixture=new Function("process",source+"\nreturn {circle};")(undefined);
  console.log(JSON.stringify(audit(),null,2));
}
