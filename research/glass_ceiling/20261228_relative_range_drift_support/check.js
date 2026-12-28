function run(){
let cases=0,flat=0,sideChange=0,sideSame=0,upDrift=0,downDrift=0,sameLegal=new Set(),equalWidth=0,eqCenter=0,eqClose=0;
let bars=[];for(let l=0;l<=12;l++)for(let h=l;h<=12;h++)for(let c=l;c<=h;c++)bars.push({l,h,c});
function loc(b){return [2*b.c-b.h-b.l,b.h-b.l||1]}
for(let a of bars)for(let b of bars){
 let [n,d]=loc(a),[m,e]=loc(b),s=+(n>0),p=+(m>0),drift=+(n*e>m*d);cases++;flat+=+(a.h===a.l||b.h===b.l)
 if(s!==p){sideChange++;if(drift!==s)throw Error('side implication')}
 else {sideSame++;sameLegal.add(s+':'+drift);upDrift+=drift;downDrift+=1-drift}
 if(a.h-a.l===b.h-b.l&&a.h>a.l){
  equalWidth++;if(drift!==+(2*(a.c-b.c)>(a.h+a.l)-(b.h+b.l)))throw Error('width')
  if(a.h+a.l===b.h+b.l){eqCenter++;if(drift!==+(a.c>b.c))throw Error('center')}
  if(a.c===b.c){eqClose++;if(drift!==+(a.h+a.l<b.h+b.l))throw Error('close')}
 }
}
if(sameLegal.size!==4)throw Error('both orientations on each same side');
return {bars:bars.length,cases,flat,sideChange,sideSame,upDrift,downDrift,equalWidth,eqCenter,eqClose,sameLegal:[...sameLegal].sort()}
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run(),null,2));