/* node research/trame_parallel/gram_cancelled_winding_moment.js : fixtures only */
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
 let checks=0,rev=0;
 const counts=Array(W+1).fill(0);
 for(let id=0;id<4**W;id++){
  const s=Array.from({length:W},(_,i)=>(id>>2*i)&3);
  const c=first(s,(a,b,c,w)=>{checks++;if(String([a,b,c])!==String(w.slice(0,3)))throw Error("cell mismatch")});
  counts[c]++;rev+=+(c!==first(s.slice().reverse()));
 }
 const yes="01232103",no="01231032";
 if(first([...yes].map(Number))!==8||first([...no].map(Number)))throw Error("witness mismatch");
 return {W,checks,words:4**W,counts,rev,yes,no};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
