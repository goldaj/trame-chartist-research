function cut(w){let had=false,sum=0;
 for(let n=1;n<=w.length;n++){
  sum+=w[n-1];if(n<3||sum%2)continue;
  const h=sum/2;
  let c=false;for(let i=0;i<n&&!c;i++){let s=0;for(let j=i;j<n;j++){s+=w[j];if(s===h){c=true;break;}if(s>h)break;}}
  if(c){had=true;continue;}if(!had||n<4)continue;
  let best=n+1,blocks=n+1,ways=0;
  for(let m=1;m<(1<<n);m++){let s=0,k=0,r=0;for(let j=0;j<n;j++)if(m&(1<<j)){s+=w[j];k++;if(j===0||!(m&(1<<(j-1))))r++;}
   if(s===h){ways++;if(k<best||(k===best&&r<blocks)){best=k;blocks=r;}}
  }
  if(ways)return {n,sum,best,blocks,ways};
 }return null;}
function audit(){let counts={},bags={},collision=null,constant=0;
 for(let i=0;i<65536;i++){let w=Array.from({length:8},(_,j)=>1+((i>>(2*j))&3)),r=cut(w);
 if(r){counts[r.n]=(counts[r.n]??0)+1;if(r.blocks<2||r.ways%2)throw Error('partition');if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.n))))throw Error('causal');}
 if(w.every(x=>x===w[0])){if(r)throw Error('constant');constant++;}
 if(!collision){let k=w.slice().sort((a,b)=>a-b).join('');bags[k]??={};bags[k][r?'yes':'no']??={w,r};if(bags[k].yes&&bags[k].no)collision=bags[k];}
 }return {total:65536,counts,constant,collision};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));