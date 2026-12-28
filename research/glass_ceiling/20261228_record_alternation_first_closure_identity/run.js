function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
function scan(w,th=2){let p=0,lo=0,hi=0,last=0,changes=0,first=0;for(let i=0;i<w.length;i++){p+=w[i];const z=p>hi?1:p<lo?-1:0;if(z){if(!first)first=z;if(last&&z!==last)changes++;last=z;hi=Math.max(hi,p);lo=Math.min(lo,p)}if(i+1>=3&&changes>=th)return {n:i+1,trigger:1,p,last,changes,first};if(i===7)return {n:i+1,trigger:0,p,last,changes,first}}return {n:w.length,trigger:0,p,last,changes,first}}
const results=[];let checks=0;for(const alphabet of [[-1,1],[-1,0,1],[-2,-1,0,1,2],[-3,-2,-1,0,1,2,3]]){
const n=alphabet.length**8;let hist=Array(9).fill(0),unit=Array(9).fill(0),realOnly=0,unitOnly=0,realEarlier=0,unitEarlier=0,same=0,capTrigger=0,trigger=0,unitTrigger=0,nontriggerDiscord=0,capDiscord=0,examples={};let tokenSet=new Set(),triggerSet=new Set(),capSet=new Set();
for(let code=0;code<n;code++){let k=code,w=[];for(let t=0;t<8;t++){w.push(alphabet[k%alphabet.length]);k=Math.floor(k/alphabet.length)}
const a=scan(w),b=scan(w.map(Math.sign)),c=scan(w.map(v=>-v));hist[a.n]++;unit[b.n]++;if(a.trigger){trigger++;capTrigger+=+(a.n===8);A(a.last===Math.sign(a.p)&&a.last===a.first,"trigger sign/first");checks++;triggerSet.add([a.n,Math.sign(a.p),a.last].join(":"))}else{capDiscord+=+(Math.sign(a.p)!==a.last);capSet.add([a.n,Math.sign(a.p),a.last].join(":"))}
if(b.trigger){unitTrigger++;A(b.n>=6,"unit minimum");A(b.last===Math.sign(b.p),"unit sign");checks++}
A(a.n===c.n&&a.trigger===c.trigger&&a.last===-c.last&&a.p===-c.p,"mirror");checks++;
tokenSet.add([a.n,Math.sign(a.p),a.last].join(":"));
if(a.trigger&&!b.trigger)realOnly++;if(b.trigger&&!a.trigger)unitOnly++;
if(a.n<b.n){realEarlier++;if(!examples.realEarlier)examples.realEarlier=w}
else if(b.n<a.n){unitEarlier++;if(!examples.unitEarlier)examples.unitEarlier=w}
else same++;
}
results.push({alphabet,n,hist,unit,trigger,unitTrigger,capTrigger,realOnly,unitOnly,realEarlier,unitEarlier,same,capDiscord,states:tokenSet.size,triggerStates:triggerSet.size,capStates:capSet.size,examples})
}
return {checks,results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
