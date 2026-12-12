const assert = ok => {if(!ok) throw Error("check failed")};
function state(m,q){
  if (new Set(m).size!==1) return "X";
  const a=q[1]-q[0], b=q[2]-q[1];
  if(a<0||b<0||(a===0&&b===0)) return "X";
  return a>b ? "A" : b>a ? "B" : "=";
}
function stream(xs){
  let open=null; const out=[];
  for(const [t,x] of xs.entries()){
    if(open!==null){
      if(x==="X"||x==="?"){
        out.push([t,open.t,x]);open=null;continue;
      }
      if((x==="A"||x==="B") && x!==open.x){
        out.push([t,open.t,open.x+x]);open=null;continue;
      }
      if(t-open.t>=2){
        out.push([t,open.t,"E"]);open=null;continue;
      }
    }else if(x==="A"||x==="B") open={t,x};
  }
  return {out,open};
}
const a=[400,425,430], b=[400,405,430];
const make=series=>series.map(x=>state([350,350,350],x));
assert(make([a,b]).join()==="A,B" && make([b,a]).join()==="B,A");
const fixture=x=>stream(make(x)).out[0][2];
assert(fixture([a,b])==="AB"&&fixture([b,a])==="BA");
const symbols=["A","B","=","X","?"];
let n=0, prefix=0, relay=0;
function visit(xs){
  if(xs.length<6){for(const x of symbols)visit([...xs,x]);return;}
  n++;const full=stream(xs).out;
  for(let i=0;i<xs.length;i++){
    const pre=stream(xs.slice(0,i+1)).out;
    assert(JSON.stringify(full.filter(x=>x[0]<=i))===JSON.stringify(pre));prefix++;
  }
  for(const [i,j,x] of full) if(x==="AB"||x==="BA"){
    assert(i>j&&i-j<=2&&xs[j]+xs[i]===x);relay++;
  }
}
visit([]);
const rows=[[[219,219,220],[226,230,240]],[[242,242,243],[350,350,460]],[[525,525,525],[585,800,900]],[[250,250,255],[300,450,500]],[[190,191,195],[200,205,250]]];
const actual=rows.map(([m,q])=>state(m,q));
console.log(JSON.stringify({n,prefix,relay,actual,parsed:stream(actual)},null,2));
