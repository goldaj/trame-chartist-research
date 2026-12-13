# GRAM — La seconde ponctuation aide surtout par ses horaires, sur la fixture

Sur 924 mots contrôlés et à compte/résidu comparables, l’excursion ±3 apporte **0,468 bit** par ses temps seuls quand les temps ±2 sont déjà connus, mais seulement **0,043 bit** par ses signes quand les signes ±2 sont connus. Avec temps et causes appariés, le second parseur ajoute **0,289 bit**, en séparant encore **230/924 mots (24,89 %)**.

| Champ conservé | États ±2 / ±3 / union | Bits conditionnels ±2 / ±3 / union | Mots encore séparés après ±2 |
|---|---:|---:|---:|
| Temps seuls | 60 / 29 / 90 | 3,244 / 1,497 / 3,712 | 320 |
| Signes seuls, ordonnés | 39 / 16 / 41 | 1,443 / 0,478 / 1,486 | 40 |
| Temps et signes appariés | 201 / 56 / 245 | 4,640 / 1,976 / 4,928 | 230 |

Les bits mesurent la discrimination entre mots synthétiques uniformes, pas l’information sur le rendement futur. Le gain marginal peut baisser avec un meilleur premier parseur ; ne pas sommer les gains des lignes. **Ablation à privilégier sur marché** : comparer le meilleur parseur unique au même parseur plus les temps du second, puis ajouter les causes à capacité et origines constantes. Aucun fit ni lecture 2022–26.

[Protocole préalable](PROTOCOL.md), version `b50aee0297cbba5e36e25378130129fa2b42170d`.

```js
const freq=new Map(), F={};
const inc=(m,k)=>m.set(k,1+(m.get(k)||0));
const en=m=>[...m.values()].reduce((s,n)=>s-(n/924)*Math.log2(n/924),0);
const run=(w,k)=>{let r=0,a=[];for(let i=0;i<12;i++){r+=w[i];if(Math.abs(r)===k){a.push([i+1,Math.sign(r)]);r=0}}return [a,r]};
for(let mask=0;mask<4096;mask++){
 const w=Array.from({length:12},(_,i)=>(mask>>i)&1?1:-1);
 if(w.reduce((s,n)=>s+n,0)!==0)continue;
 const full=[2,3].map(k=>run(w,k)), base=JSON.stringify(full.map(([a,r])=>[a.length,r]));
 inc(freq,base);
 for(const [name,project] of Object.entries({time:x=>x[0],sign:x=>x[1],paired:x=>x})){
  const [a,b]=full.map(([z])=>z.map(project)); const o=F[name]??={a:new Map(),b:new Map(),ab:new Map(),split:new Map()};
  const x=JSON.stringify([base,a]),y=JSON.stringify([base,b]),xy=JSON.stringify([base,a,b]);
  inc(o.a,x);inc(o.b,y);inc(o.ab,xy);
  const c=o.split.get(x)||{n:0,b:new Set()};c.n++;c.b.add(y);o.split.set(x,c);
 }
}
for(const [mode,o] of Object.entries(F)){
 const keys=['a','b','ab'];
 if(o.ab.size<Math.max(o.a.size,o.b.size))throw Error('refinement');
 console.log(JSON.stringify({mode,states:keys.map(k=>o[k].size),bits:keys.map(k=>en(o[k])-en(freq)),split_words:[...o.split.values()].filter(c=>c.b.size>1).reduce((s,c)=>s+c.n,0)}));
}
```
