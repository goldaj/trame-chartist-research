function run(){
 const A=(x,m)=>{if(!x)throw Error(m)};
 function border(w,mode){for(let k=Math.floor(w.length/2);k>=2;k--){if(w.slice(-k).every((v,i)=>v===(mode==="anti"?-w[i]:mode==="mirror"?w[k-1-i]:w[i])))return k}return 0}
 function first(w,mode){for(let n=4;n<=8;n++){if(mode==="fixed"?n===4:n===8||border(w.slice(0,n),mode)>0)return n}throw Error("no closure")}
 let result=[],checks=0,witness=null;
 for(let alphabet of [[-1,1],[-1,0,1]]){
 let modes=["repeat","mirror","anti","fixed"],sets=modes.map(()=>new Set()),hist=modes.map(()=>Array(5).fill(0)),trig=modes.map(()=>Array(5).fill(0)),long=modes.map(()=>0),longtrig=modes.map(()=>0),pref=0,distinct=modes.map(()=>0),words=alphabet.length**8;
 for(let n=0;n<words;n++){let w=[],v=n;for(let i=0;i<8;i++){w.push(alphabet[v%alphabet.length]);v=Math.floor(v/alphabet.length)}
 let ns=modes.map(m=>first(w,m));
 for(let j=0;j<modes.length;j++){let len=ns[j],u=w.slice(0,len),k=border(u,"repeat"),net=Math.sign(u.reduce((a,b)=>a+b,0)),closed=border(u,modes[j]);sets[j].add([len,net,k===0?0:k===2?1:2].join(","));hist[j][len-4]++;trig[j][len-4]+= +(closed>0&&modes[j]!=="fixed");long[j]+=+(k>=3);longtrig[j]+=+(closed>=3&&modes[j]!=="fixed");distinct[j]+=+(len!==ns[0]);if(j===0)A(k<3,"long exact self border impossible at first closure");if(j===2)A(closed<3,"long anti border impossible at first closure");checks+=2;
 if(j===0&&k>0)A(k===2,"first border length");checks++;
 if(j===1&&closed>=3&&!witness)witness={word:u,length:len,mirror_border:closed};
 }
 // Exhaustive theorem: any proper nonoverlap repeat/antipode k>=3 implies earlier matching length2.
 for(let len=4;len<=8;len++)for(let mode of ["repeat","anti"]){let u=w.slice(0,len),k=border(u,mode);if(k>=3){let earlier=len-k+2;A(earlier>=4&&earlier<len&&border(u.slice(0,earlier),mode)>=2,"earlier 2 match");pref++;checks++}}
 }
 result.push({alphabet,words,prefix_witnesses:pref,modes:modes.map((mode,j)=>({mode,legal_fields:sets[j].size,fields:[...sets[j]].sort(),closure_hist:hist[j],trigger_hist:trig[j],canonical_long:long[j],own_long:longtrig[j],first_length_different_from_repeat:distinct[j]}))});
 }
 return {checks,results:result,mirror_witness:witness}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
