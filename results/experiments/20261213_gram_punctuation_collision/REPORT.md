# GRAM — Deux ponctuations conservent une information de chemin

Sur les **924** mots synthétiques de 12 signes à retour nul, le contrôle apparié sur le nombre de clôtures et le résidu de chacun des deux parseurs donne **9 classes**. Dans **8 classes**, soit **860 mots sur 924 (93,07 %)**, le moment ou la cause des clôtures sépare au moins deux mots pourtant identiques selon tous les témoins statiques. Au total **245** signatures. La classe restante contient **64 mots sans aucune clôture** : le découpage ne les distingue pas.

Le rejeu réussit **24 024** contrôles de préfixe et **1 848** contrôles d’inversion. Il distingue le temps et le sens des coupures sans utiliser de durée finale d'un fragment ouvert. Ce résultat n’établit pas que le second parseur ajoute de l’information au premier seul, ni que l’information distinguée est utile à H+1/J+1. Prochain écran : comparer séparément les signatures A, B et A+B, puis un témoin qui conserve les temps mais détruit les causes. Aucun prix, modèle, prévision ni donnée 2022–26.

[Protocole](PROTOCOL.md), version gelée `7368e8e92aa4a3318a7bbb93ba531507290f6145`.

```js
function replay(){
const trace=(w,k)=>{let r=0,a=[];for(let i=0;i<w.length;i++){r+=w[i];if(Math.abs(r)===k){a.push([i+1,Math.sign(r)]);r=0}}return [a,r]};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b); const ok=b=>{if(!b)throw Error('assertion')};
const g=new Map();let words=0, prefix=0, symmetry=0;
for(let m=0;m<4096;m++){
  const w=Array.from({length:12},(_,i)=>(m>>i)&1?1:-1);
  if(w.reduce((a,b)=>a+b,0)!==0)continue;
  const full=[2,3].map(k=>trace(w,k));
  for(const [i,k] of [2,3].entries()){
    const [a,r]=full[i]; for(let j=0;j<=12;j++){ok(eq(trace(w.slice(0,j),k)[0],a.filter(x=>x[0]<=j)));prefix++}
    ok(eq(trace(w.map(x=>-x),k),[a.map(([t,s])=>[t,-s]),-r]));symmetry++;
  }
  const strata=JSON.stringify(full.map(([a,r])=>[a.length,r]));
  const bin=g.get(strata)||{n:0,types:new Set(),closed:full.some(([a])=>a.length)};bin.n++;bin.types.add(JSON.stringify(full));g.set(strata,bin);words++;
}
const b=[...g.values()]; ok(words===924);
return {words,classes:b.length,multiClasses:b.filter(c=>c.types.size>1).length,multiWords:b.filter(c=>c.types.size>1).reduce((s,c)=>s+c.n,0),noClosure:b.filter(c=>!c.closed).reduce((s,c)=>s+c.n,0),signatures:b.reduce((s,c)=>s+c.types.size,0),prefix,symmetry};
}
console.log(replay());
```
