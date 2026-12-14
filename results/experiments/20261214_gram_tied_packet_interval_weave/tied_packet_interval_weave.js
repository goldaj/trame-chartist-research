const assert = (x) => {if(!x)throw Error("fixture")};
function kind(w){
  const [a,b]=['A','B'].map(x=>[w.indexOf(x),w.lastIndexOf(x)]);
  if(a[1]<b[0]||b[1]<a[0])return 0;
  if((a[0]<b[0])===(a[1]>b[1]))return 1;
  return 2;
}
function main(){
  assert(kind("AABB")==0&&kind("ABBA")==1&&kind("ABAB")==2);
  const out={};
  for(let p=2;p<=4;p++){
    let map=new Map(), concrete=0;
    function consume(w){
      const k=kind(w);assert(k===kind(w.replaceAll('A','_').replaceAll('B','A').replaceAll('_','B')));
      for(let bits=0;bits<1<<(w.length-1);bits++){
        const P=[];let a=0,b=0;
        for(let i=0;i<w.length;i++){
          if(w[i]=='A')a++;else b++;
          if(i===w.length-1||(bits>>>i)&1){P.push([a,b]);a=0;b=0;}
        }
        const key=P.map(p=>p.join('')).join('+');
        if(!map.has(key))map.set(key,{P,W:[null,null,null]});
        map.get(key).W[k]=w;
        concrete++;
      }
    }
    function gen(w,a,b){if(!a&&!b)consume(w);else{if(a)gen(w+'A',a-1,b);if(b)gen(w+'B',a,b-1);}}
    gen('',p,p);
    const stat={concrete,groups:map.size,cert:[0,0,0],ambig:0,uniform_agree:0,wrong_cert:0,example:null,small_ties:null};
    for(const {P,W} of map.values()){
      const classes=W.filter(Boolean).length;
      const L=P.map(([a,b])=>'A'.repeat(a)+'B'.repeat(b)).join('');
      const R=P.map(([a,b])=>'B'.repeat(b)+'A'.repeat(a)).join('');
      assert(W[kind(L)]&&W[kind(R)]);
      if(classes===1)stat.cert[W.findIndex(Boolean)]++;
      else stat.ambig++;
      if(kind(L)===kind(R)){
        stat.uniform_agree++;
        if(classes>1){stat.wrong_cert++;stat.example??={packets:P,tieAB:L,tieBA:R,classes:W};if(P.length>1&&P.every(([a,b])=>a+b<=3))stat.small_ties??={packets:P,tieAB:L,tieBA:R,classes:W};}
      }
    }
    // A window emits once p events on each channel are observed; extending this
    // window by extra packets cannot modify any count in its closed prefix.
    const a=stat.example?.packets||[[p,0],[0,p]];
    const key=x=>x.map(y=>y.join('')).join('+');
    assert(key(a.concat([[2,1]]).slice(0,a.length))===key(a));
    out[p]=stat;
  }
  return out;
}
console.log(JSON.stringify(main(),null,2));