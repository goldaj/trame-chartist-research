/* node research/trame_parallel/valid_winding_pair_class.js : fixtures only */
const W=8, D=[[1,0],[0,1],[-1,0],[0,-1]];
function winding(edges,minx,maxx,miny,maxy){
 let A=0,M=0,N=0,q=0;
 for(let x=minx;x<maxx;x++)for(let y=miny;y<maxy;y++){
  let k=0;
  for(const [a,b,c,d] of edges)if(a===c&&a>x&&Math.min(b,d)===y)k+=d-b;
  A+=k;M+=(2*x+1)*k;N+=(2*y+1)*k;q+=Math.abs(k);
 }
 return [2*A,3*M,3*N,q];
}
function first(s,check=null){
 let x=0,y=0,A=0,M=0,N=0,minx=0,maxx=0,miny=0,maxy=0,prior=false,k=0;const edges=[];
 for(let i=0;i<s.length;i++){
  const [dx,dy]=D[s[i]],xx=x+dx,yy=y+dy,area=x*yy-y*xx;
  A+=area;M+=(x+xx)*area;N+=(y+yy)*area;
  edges.push([x,y,xx,yy]);x=xx;y=yy;
  minx=Math.min(minx,x);maxx=Math.max(maxx,x);miny=Math.min(miny,y);maxy=Math.max(maxy,y);
  if(x||y)continue;
  if(check){const u=winding(edges,minx,maxx,miny,maxy);check(A,M,N,u)}
  if(!k&&prior&&A===0&&(M||N))k=i+1;
  prior||=A!==0;
 }
 return k;
}
function audit(){
 const expected=new Map();
 let adjacent=0,opposite=0,checked=0;
 for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(a!==b)for(let sign=0;sign<2;sign++){
  const path=(q,p)=>[q+p,(q+1-p)%4,(q+p+2)%4,(q+3-p)%4].map(v=>v%4);
  const x=path(a,sign),y=path(b,1-sign),w=x.concat(y);
  expected.set(w.join(""),(Math.abs(b-a)===2)?"opposite":"adjacent");
 }
 for(let k=0;k<4**W;k++){
  const w=Array.from({length:W},(_,i)=>(k>>2*i)&3),d=expected.get(w.join(""));
  if((first(w)>0)!==!!d)throw Error("class mismatch "+w);
  adjacent+=+(d==="adjacent");opposite+=+(d==="opposite");checked++;
 }
 return {checked,adjacent,opposite,distinct:expected.size};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
