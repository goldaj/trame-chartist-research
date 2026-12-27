function run(){
const A=(x,m)=>{if(!x)throw Error(m)},K=(r)=>5*r[1]-3*r[0]-2*r[2],round=x=>Math.sign(x)*Math.floor((Math.abs(x)+50)/100),mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
for(let a=-120;a<=120;a++)for(let b=-100;b<=100;b++){let y=[a+5*b,a+7*b,a+10*b];A(K(y)===0,"affine");A(Math.abs(K(y.map(round)))<=5,"round bound");A(K(y.map(x=>x+10000))===0,"translation")}
let runs=[];
for(let seed=20261227;seed<=20261242;seed++){
let z=seed;function rand(){z^=z<<13;z^=z>>>17;z^=z<<5;return(z>>>0)/4294967296}function draw(a){return Math.floor(rand()*(2*a+1))-a}
let a=20000,b=100,c5=0,c50=0,latent=[[],[],[]];
for(let t=0;t<4755;t++){a+=draw(100);b+=draw(20);c5+=draw(5);c50+=draw(50);for(let j of [0,1,2])latent[j].push([a+5*b,a+7*b+[0,c5,c50][j],a+10*b])}
let obs=[["AFFINE-ROUND",0,true],["SMALL-RAW",1,false],["SMALL-ROUND",1,true],["LARGE-ROUND",2,true]];
A(latent[0].every(r=>K(r)===0),"undefined true affine");
for(let [name,j,isround] of obs){let arr=latent[j].map(r=>isround?r.map(round):r),truth=latent[j];if(j===0)A(arr.every(r=>Math.abs(K(r))<=5),"bounded");
for(let [target,extract] of [["K",K],["10Y",r=>r[2]]]){let y=arr.map(extract),t=truth.map(extract),diff=y.slice(1).map((v,i)=>v-y[i]),dtrue=t.slice(1).map((v,i)=>v-t[i]),cases=diff.slice(0,-1).map((v,i)=>({x:+(v>0),y:+(diff[i+1]>0),tie:diff[i+1]===0,truth:+(dtrue[i+1]>0)})),tr=cases.slice(0,3000),te=cases.slice(3000),counts=[[.5,.5],[.5,.5]];for(let x of tr)counts[x.y][x.x]++;let f=counts.map(r=>r.map(v=>v/(r[0]+r[1]))),p=te.map(x=>+(f[1][x.x]>f[0][x.x])),y2=te.map(x=>x.y);
function ba(d){let n=[0,0],k=[0,0];for(let i=0;i<d.length;i++){n[y2[i]]++;k[y2[i]]+=+(d[i]===y2[i])}return n.every(Boolean)?(k[0]/n[0]+k[1]/n[1])/2:null}
let trueDefined=dtrue.some(x=>x>0)&&dtrue.some(x=>x<=0);runs.push({seed,name,target,train:tr.length,test:te.length,LAST:ba(p),PERSIST:ba(te.map(x=>x.x)),REVERSE:ba(te.map(x=>1-x.x)),tie:mean(te.map(x=>+x.tie)),true_direction_agreement:trueDefined?mean(te.map(x=>+(x.truth===x.y))):null,learned:[+(f[1][0]>f[0][0]),+(f[1][1]>f[0][1])]});
}}
}
let summary=[];for(let name of ["AFFINE-ROUND","SMALL-RAW","SMALL-ROUND","LARGE-ROUND"])for(let target of ["K","10Y"]){let z=runs.filter(x=>x.name===name&&x.target===target);summary.push({name,target,mean:mean(z.map(x=>x.LAST)),min:Math.min(...z.map(x=>x.LAST)),max:Math.max(...z.map(x=>x.LAST)),at_least_60:z.filter(x=>x.LAST>=.6).length,reverse_mean:mean(z.map(x=>x.REVERSE)),persist_mean:mean(z.map(x=>x.PERSIST)),tie_mean:mean(z.map(x=>x.tie)),truth_agreement:z.some(x=>x.true_direction_agreement===null)?null:mean(z.map(x=>x.true_direction_agreement))})}
return{fixtures:"PASS",runs,summary}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
