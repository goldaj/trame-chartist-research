function run(){
let n=0,nonzero=0,ex=0,eq=0,bodyResidual=0,side=0,cases=new Map(),joint=new Set(),cross=new Set();
for(let p=0;p<=8;p++)for(let l=0;l<=8;l++)for(let h=l;h<=8;h++)for(let o=l;o<=h;o++)for(let c=l;c<=h;c++){
 let g=Math.sign(o-p),s=+(c>p),t=+(g>0?l<o:g<0?h>o:false),f=+(g>0?l<=p:g<0?h>=p:false),b=+(g>0?c<o:g<0?c>o:false),cl=+(g>0?c<=p:g<0?c>=p:false);n++;
 if(f&&!t||b&&!t||cl&&!f||cl&&!b)throw Error('implication');
 if(g===0){if(t||f||b||cl)throw Error('null');continue}
 nonzero++;let implied=g>0?1-s:s;
 if(cl!==implied){ex++;if(!(g<0&&c===p))throw Error('alias exception');}
 eq+=+(g<0&&c===p);
 bodyResidual+=+(b!==cl);side+=+(f!==cl);
 let id=[g,s,t,f,b,cl].join(':');cases.set(id,(cases.get(id)||0)+1);joint.add([t,f,b,cl].join(':'));cross.add([t,f,cl].join(':'));
}
if(ex!==eq||cross.size!==4)throw Error('coverage');
return {n,nonzero,exceptions:ex,bodyResidual,fillResidual:side,jointLegal:[...joint].sort(),jointPriorLegal:cross.size,fullLegal:cases.size,counts:Object.fromEntries([...cases].sort())}
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run(),null,2));