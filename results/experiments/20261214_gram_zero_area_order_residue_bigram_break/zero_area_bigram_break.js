const assert = (ok) => {if (!ok) throw Error("fixture");};
const dx=[1,-1,0,0],dy=[0,0,1,-1],M="RLUD";
function classify(w) {
  let x=0,y=0,a=0,S=[];
  for(let i=0;i<w.length;i++){
    const j=w[i];
    a+=x*dy[j]-y*dx[j];
    x+=dx[j];y+=dy[j];
    if(S.length&&(S.at(-1)^1)===j) S.pop();else S.push(j);
    if(!x&&!y)return {n:i+1,a,yes:a===0&&S.length>0};
  } return null;
}
function main() {
  const metrics={};
  for(const n of [12,14]){
    let primitive=0, zero=0, residue=0;
    const G=[new Map(),new Map()], w=Array(n).fill(0);
    const examples=[null,null];
    function visit(i,x,y,s){
      if(i&&!x&&!y&&i<n)return;
      if(Math.abs(x)+Math.abs(y)>n-i)return;
      if(i===n){
        primitive++;
        if(s)return;
        zero++;
        const r=classify(w);
        assert(r.n===n&&r.a===0);
        const j=Number(r.yes);
        residue+=j;
        const h=[0,0,0,0], b=Array(16).fill(0), c=Array(64).fill(0);
        for(let k=0;k<n;k++){
          h[w[k]]++;
          if(k>0)b[4*w[k-1]+w[k]]++;
          if(k>1)c[16*w[k-2]+4*w[k-1]+w[k]]++;
        }
        const bkey=String.fromCharCode(...h,w[0],w[n-1],...b);
        const full=bkey+String.fromCharCode(...c);
        const word=w.map(a=>M[a]).join("");
        for(const [z,key] of [[0,bkey],[1,full]]){
          const m=G[z].get(key)||[null,null];m[j]??=word;G[z].set(key,m);
          if(!examples[z]&&m.every(Boolean))examples[z]=m.slice();
        }
        return;
      }
      for(let j=0;j<4;j++){w[i]=j;visit(i+1,x+dx[j],y+dy[j],s+2*x*dy[j]);}
    }
    visit(0,0,0,0);
    function replay(word){
      const a=[...word].map(x=>M.indexOf(x)), P=[];
      for(const k of a){if(P.length&&(P.at(-1)^1)===k)P.pop();else P.push(k);}
      return [word,P.map(k=>M[k]).join(""),classify(a)];
    }
    metrics[n]={primitive,zero,residue,cells:G.map(g=>g.size),mixed:G.map(g=>[...g.values()].filter(c=>c.every(Boolean)).length),examples:examples.map(p=>p?.map(replay)||null)};
  }return metrics;
}
console.log(JSON.stringify(main(),null,2));