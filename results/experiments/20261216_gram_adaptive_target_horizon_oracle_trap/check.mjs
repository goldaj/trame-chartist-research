const n=8, H=[2,4,8], m={n:0, cumulative: {change:0,oracle:0,preselected:0}, step:{change:0,oracle:0,preselected:0}};
function count(k,y){
 const w=m[k];
 w.change+=+(new Set(y).size>1);
 for(const d of [false,true]){
  w.oracle+=+(y.some(v=>v===d));
  for(let prior=0;prior<3;prior++)w.preselected+=+(y[prior]===d);
 }
}
function go(a=[]){
 if(a.length===n){
  m.n++;
  count("cumulative",H.map(x=>a.slice(0,x).reduce((s,v)=>s+v,0)>0));
  count("step",H.map(x=>a[x-1]>0));return;
 }
 for(const v of [-1,0,1])go([...a,v]);
}
go();
for(const k of ["cumulative","step"]){
 const p=m[k];
 if(p.oracle!==m.n+p.change||p.preselected!==3*m.n)throw Error("fixture");
 p.oraclePct=100*p.oracle/(2*m.n);p.preselectedPct=100*p.preselected/(6*m.n);
}
console.log(JSON.stringify(m,null,2));
