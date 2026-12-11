function d(n,p){
 const [a,b,c]=n,[x,y,z]=p,A=a*b*c;
 return A*A+2*x*y*z*A-(x*b*c)**2-(y*a*c)**2-(z*a*b)**2;
}
function cuts(w){
 const n=[0,0,0],p=[0,0,0];let ready=false,k=0,r=0,q=0,s=0,allPos=0;
 for(let i=0;i<w.length;i++){
  const t=w[i]>>1;n[t]++;p[t]+=w[i]%2?1:-1;
  if(n.some(m=>m<2))continue;
  const det=d(n,p);
  if(det<0){
   if(!r)r=i+1;
   if(ready&&!k){k=i+1;allPos=+(p.every(v=>v>0));}
  }else ready=true;
  if(!q&&p[0]*p[1]*p[2]<0)q=i+1;
  if(!s&&p.every(q=>q>0))s=i+1;
 }
 return [k,r,q,s,allPos];
}
function sweep(){
 const words=6**8,c={words,main:0,negative_determinant:0,negative_triangle:0,all_pos:0,positive_at_boundary:0,triangle_diff:0,any_det_diff:0};
 let ex=[],w=Array(8).fill(0);
 for(let z=0;z<words;z++){
  let t=z;for(let i=0;i<8;i++){w[i]=t%6;t=Math.floor(t/6);}
  const [k,r,q,s,pos]=cuts(w);
  if(k){c.main++;c.positive_at_boundary+=pos;if(pos&&!ex.length)ex=w.slice();}
  if(r)c.negative_determinant++;if(q)c.negative_triangle++;if(s)c.all_pos++;
  if(k!==q)c.triangle_diff++;if(k!==r)c.any_det_diff++;
 }
 return {counts:c,all_positive_example:ex};
}
console.log(JSON.stringify(sweep(),null,2));