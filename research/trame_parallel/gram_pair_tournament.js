function mark(w){let h=[0,0,0],g=[0,0,0],b=[0,0,0],v=0,u=0,a=0,prev=-1;for(let j=1;j<=w.length;j++){
const x=+w[j-1];for(let o=0;o<3;o++){const q=(o+1)%3;if(x===q)g[o]+=h[o];if(x===o)g[o]-=h[q];if(prev===o&&x===q)b[o]++;if(prev===q&&x===o)b[o]--;}h[x]++;prev=x;
const cyc=z=>z.every(x=>x>0)||z.every(x=>x<0);
if(cyc(g)){if(!u)u=j;if(!v&&b.every(x=>x!==0)&&!cyc(b))v=j;}
if(!a&&cyc(b))a=j;
}return [v,u,a];}
function audit(){let n=0,close=0,all=0,local=0,witness=null;const m=new Map();for(let l=1;l<=11;l++)for(let i=0;i<3**l;i++){const w=i.toString(3).padStart(l,"0"),f=mark(w);n++;close+=Boolean(f[0]);all+=Boolean(f[1]);local+=Boolean(f[2]);if(String(mark(w.replace(/[012]/g,x=>String((+x+1)%3))))!==String(f))throw Error("rotation");
for(let j=1;j<=l;j++)if(String(mark(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
const key=[l,w[0],w.at(-1),...[0,1,2].map(x=>w.split(x).length-1),f[1],f[2]].join(":");let p=m.get(key);if(!witness&&p&&p.f[0]!==f[0])witness={A:p,B:{w,f},key};if(!p)m.set(key,{w,f});}
return {n,close,all,local,witness};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
