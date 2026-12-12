class Ledger {
  constructor(first,last) {
    this.start=BigInt(first);this.limit=BigInt(last);this.cursor=this.start;
    this.rows=[];this.pages=new Map();
  }
  accept(page) {
    const {from,next,rows}=page;
    const a=BigInt(from), b=BigInt(next);
    const pin=JSON.stringify(page);
    if(this.pages.has(from)){
      if(this.pages.get(from)!==pin)throw Error("replayed cursor changed content");
      return 0;
    }
    if(a!==this.cursor || b<=a || b>=this.limit || !rows.length)throw Error("cursor");
    for(let i=0;i<rows.length;i++){
      const r=rows[i];
      if(r.length!==5 || !Number.isSafeInteger(r[0]) || r[0]<0 || BigInt(r[1])<this.start || BigInt(r[1])>=this.limit ||
         !(r[2]==="b"||r[2]==="s") || !Number.isSafeInteger(r[3]) || r[3]<=0 ||
         !Number.isSafeInteger(r[4]) || r[4]<=0)throw Error("row");
      if(i && (r[0]<=rows[i-1][0] || BigInt(r[1])<BigInt(rows[i-1][1])))throw Error("internal order");
    }
    const last=this.rows.at(-1);
    let overlap=0;
    while(last && overlap<rows.length && rows[overlap][0]<=last[0])overlap++;
    if(overlap){
      if(JSON.stringify(rows.slice(0,overlap))!==JSON.stringify(this.rows.slice(-overlap)))
        throw Error("not an exact replay of the suffix");
    }
    if(overlap===rows.length || (last && BigInt(rows[overlap][1])<BigInt(last[1])))throw Error("stalled/order");
    this.rows.push(...rows.slice(overlap).map(x=>x.slice()));
    this.cursor=b;
    this.pages.set(from,pin);
    return rows.length-overlap;
  }
}
function test(){
  const q=new Ledger("100","400");
  const x=[10,"120","b",2,4],y=[12,"175","s",9,4],z=[13,"175","b",3,5],
        w=[17,"205","s",1,5],u=[18,"260","b",4,6],v=[19,"280","b",1,6];
  const a={from:"100",next:"176",rows:[x,y]},b={from:"176",next:"206",rows:[y,z,w]};
  if(q.accept(a)!==2 || q.accept(b)!==2 || q.accept(a)!==0 || q.accept(b)!==0) throw Error("valid");
  const bad=[
    {...b,rows:[y,z]}, // changed historical replay
    {from:"200",next:"240",rows:[u]}, // wrong predecessor
    {from:"206",next:"206",rows:[u]}, // stalled cursor
    {from:"206",next:"270",rows:[w]}, // no progress in IDs
    {from:"206",next:"270",rows:[[17,"205","s",7,5],u]}, // collision
    {from:"206",next:"270",rows:[z,u]}, // overlap not a suffix
    {from:"206",next:"270",rows:[[18,"199","b",4,6]]}, // across-boundary time
    {from:"206",next:"270",rows:[v,u]}, // internal order
    {from:"206",next:"400",rows:[u]}, // outside cursor bound
    {from:"206",next:"270",rows:[[18,"401","b",4,6]]} // outside time bound
  ];
  for(const p of bad){
    let rejected=false;try{q.accept(p);}catch{rejected=true;}
    if(!rejected || q.cursor!==206n || q.rows.length!==4)throw Error("bad page was not atomic");
  }
  const vol=rows=>rows.reduce((s,x)=>s+x[3],0);
  const merged=[...a.rows,...b.rows];
  return {accepted:q.rows.length,rejected:bad.length,genuine_volume:vol(q.rows),
    concat_volume:vol(merged),time_dedupe_volume:vol([...new Map(merged.map(x=>[x[1],x])).values()])};
}
console.log(JSON.stringify(test()));
