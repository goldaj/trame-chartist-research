function parse(rows){
 let slow=0, pending=null,last=-Infinity,out=[];
 for(const [t,p] of rows){
   if(t<=last)throw Error('clock');last=t;
   if(p===null){slow=0;pending=null;continue;}
   if(pending&&t-pending[0]>12){out.push([t,pending[0],'expire']);pending=null;}
   if(p.s){
      if(slow&&slow!==p.s)pending=[t,p.s];
      slow=p.s;
   }
   if(p.f&&pending&&p.b>=pending[0]&&p.b<t&&t>pending[0]){
      out.push([t,pending[0],p.f===pending[1]?'agree':'opposite']);
      pending=null;
   }
 }
 return out;
}
function eq(a,b){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify([a,b]));}
const a=[[0,{s:1}],[4,{s:-1,f:-1,b:0}],[8,{f:1,b:4}]];
eq(parse(a),[[8,4,'opposite']]);
eq(parse(a.slice(0,2)),[]);
eq(parse([[0,{s:1}],[4,{f:1,b:0}],[8,{s:-1,f:-1,b:4}]]),[]);
eq(parse([[0,{s:1}],[4,{s:-1}],[6,{f:-1,b:2}]]),[]);
eq(parse([[0,{s:1}],[4,{s:-1}],[8,null],[12,{f:-1,b:8}]]),[]);
eq(parse([[0,{s:1}],[4,{s:-1}],[16,{f:-1,b:12}]]),[[16,4,'agree']]);
eq(parse([[0,{s:1}],[4,{s:-1}],[20,{f:-1,b:16}]]),[[20,4,'expire']]);
const A=(s,f,b)=>({s,f,b});
let agree=0,opposite=0,expire=0,prefix=0;
for(let m=0;m<7**5;m++){
 const v=Array.from({length:5},(_,k)=>{
    const t=k*4,b=t-4;
    return [t,[{},A(1,0,b),A(-1,0,b),A(0,1,b),A(0,-1,b),A(-1,-1,b),null][Math.floor(m/7**k)%7]];
 });
 const out=parse(v);
 for(const row of out){
   agree+=Number(row[2]==='agree');opposite+=Number(row[2]==='opposite');expire+=Number(row[2]==='expire');
 }
 for(let k=0;k<=v.length;k++){eq(parse(v.slice(0,k)),out.filter(r=>r[0]<4*k));prefix++;}
 const shifted=v.map(([t,p])=>[t+37,p===null?null:(p.b===undefined?p:{...p,b:p.b+37})]);
 eq(parse(shifted),out.map(([t,s,v])=>[t+37,s+37,v]));
}
console.log(JSON.stringify({streams:7**5,prefix,agree,opposite,expire}));
