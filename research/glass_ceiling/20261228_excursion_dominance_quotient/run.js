function run(){
function A(x,msg){if(!x)throw Error(msg)}
function ext(w){let a=0,b=0,ia=0,ja=0,ib=0,jb=0;for(let i=0;i<w.length-1;i++)for(let j=i+1;j<w.length;j++){let v=w[j]-w[i];if(v>a){a=v;ia=i;ja=j}if(-v>b){b=-v;ib=i;jb=j}}
return {a,b,ia,ja,ib,jb,dom:Math.sign(a-b),ord:Math.sign(ja-jb),rel:!a||!b?0:ja<ib?-1:jb<ia?1:0}}
function word(k,n){let w=[];for(let j=0;j<n;j++){w.push(k%3-1);k=Math.floor(k/3)}return w}
function verify(w){let z=ext(w),a=Math.min(...w),b=Math.max(...w),R=b-a,up=w.indexOf(a)<w.lastIndexOf(b),down=w.indexOf(b)<w.lastIndexOf(a),first=Math.sign(w.indexOf(b)-w.indexOf(a));
if(R>0){A((z.a===R)===up&&(z.b===R)===down&&(up||down),"range equivalence");A(z.dom===Number(up)-Number(down),"quotient")}else A(z.dom===0&&z.a===0&&z.b===0,"constant");
A(z.rel===0,"overlap");let m=ext(w.map(x=>-x)),q=ext(w.map(x=>3*x+2));A(z.dom===-m.dom&&z.ord===-m.ord&&z.a===m.b&&z.b===m.a,"reflection");A(z.dom===q.dom&&z.ord===q.ord&&3*z.a===q.a&&3*z.b===q.b,"scale");return {dom:z.dom,ord:z.ord,R,first,up,down}}
const all={};for(let name of ["TERNARY","WALK"]){let n=name==="TERNARY"?9:8,ct={},wrong=0,both=0,constant=0;for(let i=0;i<3**n;i++){let w=word(i,n);if(name==="WALK"){let p=[0];for(let x of w)p.push(p.at(-1)+x);w=p}let r=verify(w);ct[[r.dom,r.ord]]=(ct[[r.dom,r.ord]]||0)+1;wrong+=+(r.dom!==r.first);both+=+(r.R>0&&r.up&&r.down);constant+=+(r.R===0)}all[name]={count:3**n,states:ct,first_disagreement:wrong,both_full_range:both,constant}}
let witness=[];for(let n=2;n<=5&&witness.length===0;n++)for(let i=0;i<3**n;i++){let w=word(i,n),r=verify(w);if(r.dom!==r.first)witness.push({w,dom:r.dom,first:r.first,up:r.up,down:r.down})}
return {all,minimal_witnesses:witness,assertions:"range equivalence, quotient, overlap, reflection, scale passed"}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
