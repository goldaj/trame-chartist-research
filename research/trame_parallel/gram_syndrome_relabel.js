/* Case-by-case invariance of the first shared nonzero syndrome. */
function audit(){
  const natural=[1,2,3,4,5,6,7], swap=[1,3,2,4,5,6,7];
  const linear=natural.map(x=>x^((x&2)>>1)); // invertible shear on F2^3
  const s=(m,w)=>w.reduce((v,k,j)=>v^((m>>j&1)?k:0),0);
  const pop=m=>natural.reduce((v,k)=>v+((m>>(k-1))&1),0);
  const good=(a,b)=>a!==0&&a===b;
  const c={pairs:0,original:0,renamed_linear_diff:0,renamed_swap_diff:0,
           one_swap_diff:0,one_swap_final_count:0,original_but_unequal_count:0,
           equal_count_only:0};
  const witnesses={};
  for(let m=0;m<128;m++)for(let n=0;n<128;n++){
    const a=s(m,natural), b=s(n,natural), u=s(m,swap), v=s(n,swap);
    if((a^u)!==((m>>1&1)^(m>>2&1)) || (b^v)!==((n>>1&1)^(n>>2&1)))throw Error("swap mask");
    const start=good(a,b), lin=good(s(m,linear),s(n,linear)), p=good(u,v), q=good(a,v);
    if(lin!==start)throw Error("linear transform changed the predicate");
    c.pairs++; c.original+=start; c.renamed_linear_diff+=lin!==start; c.renamed_swap_diff+=p!==start;
    c.one_swap_diff+=q!==start; c.one_swap_final_count+=q;
    c.original_but_unequal_count+=start&&pop(m)!==pop(n);
    c.equal_count_only+=!start&&pop(m)===pop(n)&&pop(m)!==0;
    if(p!==start&&!witnesses.common_swap)witnesses.common_swap={m,n,a,b,u,v};
    if(q!==start&&!witnesses.single_swap)witnesses.single_swap={m,n,a,b,u,v};
  }
  return {counts:c,witnesses};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
