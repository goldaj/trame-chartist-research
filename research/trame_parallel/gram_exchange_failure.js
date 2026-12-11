function edge(x,y){const a=Math.floor(x/3)===Math.floor(y/3),b=x%3===y%3;return a!==b;}
function cut(w){for(let n=3;n<=w.length;n++){
 let paths=0,where=[0,0,0],first=null;
 for(let a=0;a<n-2;a++)for(let b=a+1;b<n-1;b++){
 const c=n-1, x=w[a],y=w[b],z=w[c];if(x===y||x===z||y===z)continue;
 const e=[edge(x,y),edge(y,z),edge(x,z)];
 if(e.filter(Boolean).length!==2)continue;
 const center=e[0]&&e[2]?a:e[0]&&e[1]?b:c;
 paths++;where[[a,b,c].indexOf(center)]++;first??=[a,b,c,center];
 }
 if(paths)return {n,paths,where,first};
}return null;}
function audit(){let counts={},bags={},collision=null,flat=0,axis=0;
for(let i=0;i<59049;i++){
 const w=Array.from({length:5},(_,k)=>Math.floor(i/9**k)%9),z=cut(w);
 if(w.every(x=>x===w[0])){if(z)throw Error('constant');flat++;}
 if(w.every(x=>x%3===w[0]%3)||w.every(x=>Math.floor(x/3)===Math.floor(w[0]/3))){if(z)throw Error('single axis clique');axis++;}
 if(z){counts[z.n]=(counts[z.n]??0)+1;
 const [a,b,c,m]=z.first,end=[a,b,c].filter(i=>i!==m);
 if(edge(w[end[0]],w[end[1]])||end.some(i=>!edge(w[m],w[i])))throw Error('exchange');
 if(JSON.stringify(z)!==JSON.stringify(cut(w.slice(0,z.n))))throw Error('causal');}
 if(!collision){let k=w.slice().sort((x,y)=>x-y).join('');bags[k]??={};bags[k][z?.n??0]??={w,z};if(Object.keys(bags[k]).length>1)collision=Object.values(bags[k]);}
}return{total:59049,counts,flat,axis,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));