// Three latent votes, each observation gives one same/opposite relation.
const pairs=[[0,1],[1,2],[0,2]];
function solve(w){
 let live=255,seen=[0,0,0],cut=0,repeat=0;
 for(let j=0;j<w.length;j++){
  const k=w[j]>>1,z=w[j]&1,[a,b]=pairs[k];
  seen[k]|=1<<z;if(!repeat&&seen[k]===3)repeat=j+1;
  for(let h=0;h<8;h++)if((((h>>a)^(h>>b))&1)!==z)live&=~(1<<h);
  if(!cut&&!live)cut=j+1;
 }
 return [cut,repeat];
}
function audit(){
 let n=0,early=0,after=0,only=0,first=null;
 for(let k=2;k<=7;k++)for(let i=0;i<6**k;i++){
  const w=i.toString(6).padStart(k,'0').split('').map(Number),x=solve(w);n++;
  if(x[0]&&x[1]&&x[0]<x[1])early++;
  if(x[0]&&x[1]&&x[0]>x[1])after++;
  if(x[0]&&!x[1]){only++;if(!first)first={w,x};}
  if(k<=4)for(let j=0;j<=k;j++)if(solve(w.slice(0,j)).some((v,l)=>v!==(x[l]<=j?x[l]:0)))throw Error('future');
 }
 if(!first||!early||after)throw Error('containment');
 return {n,early,after,only,first};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
