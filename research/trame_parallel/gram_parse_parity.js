function count(w){const f=[1];for(let j=1;j<=w.length;j++){let g=0;if(j>=2&&w[j-2]!==w[j-1])g+=f[j-2];if(j>=3&&w[j-3]===w[j-1]&&w[j-2]!==w[j-1])g+=f[j-3];f.push(g);}return f;}
function brute(w,i=0){if(i===w.length)return 1;return (i+1<w.length&&w[i]!==w[i+1]?brute(w,i+2):0)+(i+2<w.length&&w[i]===w[i+2]&&w[i]!==w[i+1]?brute(w,i+3):0);}
function separators(f){let ambiguous=0,parity=0;for(let j=1;j<f.length;j++){if(f[j]>1&&!ambiguous)ambiguous=j;if(f[j]>1&&f[j-1]>1&&f[j-1]%2===0&&f[j]%2===1&&!parity)parity=j;}return [ambiguous,parity];}
function audit(){let n=0,support=0,amb=0,example=null;const old=new Map();for(let l=1;l<=14;l++)for(let i=0;i<2**l;i++){const w=i.toString(2).padStart(l,"0"),f=count(w),g=separators(f);n++;if(brute(w)!==f[l])throw Error("recurrence");if(JSON.stringify(f)!==JSON.stringify(count(w.replace(/[01]/g,x=>x==="0"?"1":"0"))))throw Error("symmetry");
for(let j=1;j<=l;j++)if(JSON.stringify(separators(f.slice(0,j+1)))!==JSON.stringify(g.map(x=>x<=j?x:0)))throw Error("prefix");
amb+=Boolean(g[0]);support+=Boolean(g[1]);const key=[l,w[0],w.at(-1),[...w].filter(x=>x==="1").length,g[0],f[l]].join(":");let p=old.get(key);if(!example&&p&&p.g[1]!==g[1])example={key,A:p,B:{w,f,g}};if(!p)old.set(key,{w,f,g});}
if(!example||!support)throw Error("no witness");return {n,support,amb,example};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
