function brute(x){let out=0,last=0,k=0;for(const z of x){k=z===0?0:z===last?k+1:1;out=Math.max(out,k);last=z;}return out;}
function edge(x){let k=0;while(x[0]&&x[k]===x[0])k++;return [x[0],k];}
function replay(){
 let paths=[[]];for(let i=0;i<8;i++)paths=paths.flatMap(a=>[-1,0,1].map(x=>[...a,x]));
 const out=Array.from({length:7},(_,i)=>({cut:i+1,n:0,under:0,jointDiff:0,maxGap:0}));
 for(const x of paths)for(const o of out){
   const a=x.slice(0,o.cut),b=x.slice(o.cut),ra=edge([...a].reverse()),lb=edge(b);
   const full=brute(x),known=Math.max(brute(a),brute(b)),bridge=ra[0]!==0&&ra[0]===lb[0]?ra[1]+lb[1]:0;
   o.n++;o.under+=known<full;o.jointDiff+=Math.max(known,bridge)!==full;o.maxGap=Math.max(o.maxGap,full-known);
 }
 return out;
}
console.log(JSON.stringify(replay(),null,2));
