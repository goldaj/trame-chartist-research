// node fixture.js
const minute=60000, day=1440*minute;
function inspect(rows,start){
 if(!Number.isSafeInteger(start)||start%day!==0) throw Error("not midnight UTC");
 const end=start+day, known=new Map();
 for(const x of rows){
   if(x.t<start||x.t>=end)continue;
   if(!Number.isSafeInteger(x.t)||x.t%minute!==0)throw Error("off grid");
   if(x.received===null||x.received>end)continue;
   if(!Number.isSafeInteger(x.received)||x.received<x.t+minute)throw Error("not closed");
   if(known.has(x.t))throw Error("duplicate");
   known.set(x.t,x.close);
 }
 return [known.get(end-minute)??null,known.size===1440,known.size];
}
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("unexpected");};
let n=0;
for(const d of ["2020-02-29","2021-03-14","2021-11-07"]){
 const t=Date.parse(d+"T00:00:00Z");
 const rows=Array.from({length:1440},(_,i)=>({t:t+i*minute,received:t+(i+1)*minute,close:i}));
 eq(inspect(rows,t),[1439,true,1440]); n++;
 eq(inspect([...rows,{t:t+day,received:t+day+minute,close:999}],t),[1439,true,1440]); n++;
 eq(inspect(rows.filter((_,i)=>i!==10),t),[1439,false,1439]); n++;
 eq(inspect([...rows.slice(0,-1),{...rows[1439],received:t+day+1}],t),[null,false,1439]); n++;
 eq(inspect([...rows.slice(0,-1),{...rows[1439],received:null}],t),[null,false,1439]); n++;
 for(const off of [rows[1439],{...rows[14],t:rows[14].t+1}]){
  let ok=false;
  try{inspect([...rows,off],t)}catch{ok=true}
  if(!ok)throw Error("malformed fixture not rejected");
  n++;
 }
}
console.log(n+" assertions passed");