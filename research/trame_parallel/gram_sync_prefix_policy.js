function run(){
const d=[["0","10","11"],["1","00","01"]];
const first=()=>({policy:0,open:"",words:[]});
function parse(bits,s=first(),adapt=true){
 let {policy,open}=s,words=[...s.words];
 for(const c of bits){
   open+=c;const k=d[policy].indexOf(open);
   if(k>=0){words.push(k);open="";policy=adapt?+(k===2):0;}
   else if(!d[policy].some(w=>w.startsWith(open)))throw Error("undecodable prefix");
 }
 return {policy,open,words};
}
function encode(s,adapt){
 let p=0,b="";
 for(const k of s.words){b+=d[p][k];p=adapt?+(k===2):0;}
 if(p!==s.policy)throw Error("mismatch");
 return b+s.open;
}
const C={words:2**9,different_fixed:0,needs_open_state:0,chunk_roundtrip:0,reset_changes_decoding:0,witness:null};
for(let i=0;i<C.words;i++){
 const b=i.toString(2).padStart(9,"0"),a=parse(b),z=parse(b,first(),false);
 if(encode(a,true)!==b||encode(z,false)!==b)throw Error("roundtrip");
 const split=parse(b.slice(0,4)),res=parse(b.slice(4),split);
 if(JSON.stringify(a)!==JSON.stringify(res))throw Error("chunk mismatch");
 C.chunk_roundtrip++;
 const reset=parse(b.slice(4),{...first(),words:split.words});
 C.reset_changes_decoding+=+(JSON.stringify(a)!==JSON.stringify(reset));
 C.needs_open_state+=+(split.open!=="");
 const bd=s=>{let p=0,n=0;return s.words.map(k=>{n+=d[p][k].length;p=+(k===2);return n;})};
 const bf=s=>{let n=0;return s.words.map(k=>(n+=d[0][k].length));};
 const diff=JSON.stringify(bd(a))!==JSON.stringify(bf(z));C.different_fixed+=+diff;
 if(!C.witness&&diff)C.witness={bits:b,adaptive:bd(a),fixed:bf(z)};
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
