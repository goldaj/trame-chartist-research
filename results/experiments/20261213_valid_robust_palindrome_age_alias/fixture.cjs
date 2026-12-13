const A=x=>{if(!x)throw Error("fixture");};
function first(seq,pat,k) {
 let a=[0,99,99];
 for(let i=0;i<seq.length;i++){
  const c=seq[i];if(c===0)continue;
  const b=[99,99,99];
  for(let j=0;j<3;j++)for(const d of [-1,1]){
    const u=j+Number(d===pat[j]);if(u<3)b[u]=Math.min(b[u],a[j]+Number(c!==d));
  }
  a=b;if(Math.min(...a)>k)return i+1;
 }
 return 0;
}
function has(s,start,p,flip){
 let j=0;
 for(let i=start;i<s.length;i++){
   if((i===flip?-s[i]:s[i])===p[j]&&++j===3)return true;
 }
 return false;
}
function suffix(s,p,k) {
 for(let n=1;n<=s.length;n++){
  const start=s.length-n;
  if(!has(s,start,p,-1))continue;
  if(k===0)return n;
  let ok=true;for(let i=start;i<s.length;i++)if(s[i]&&!has(s,start,p,i)){ok=false;break;}
  if(ok)return n;
 }
 return 0;
}
const row={n:0,cells:0};
for(let k=0;k<=1;k++)row[k]={present:0,different_deadline:0,same_deadline:0};
for(let w=0;w<3**11;w++){
 let l=w; const s=[];
 for(let i=0;i<11;i++){s.push(l%3-1);l=Math.floor(l/3);}
 if(s.filter(Boolean).length<8)continue;
 row.n++;
 const rev=s.slice().reverse();
 for(const p of [[1,-1,1],[-1,1,-1]])for(let k=0;k<=1;k++){
  const a=first(s,p,k), b=first(rev,p,k);
  A(Boolean(a)===Boolean(b)&&b===suffix(s,p,k));
  row.cells++;
  if(a){row[k].present++;row[k][a===b?"same_deadline":"different_deadline"]++;}
 }
}
console.log(JSON.stringify(row,null,2));