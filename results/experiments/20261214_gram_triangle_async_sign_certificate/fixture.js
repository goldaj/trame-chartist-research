function cmp(a,b){return Math.sign(a[0]*b[1]-b[0]*a[1]);}
function env(x){const s=x.slice().sort(cmp);return [s[0],s.at(-1)];}
function signs(a,b){const x=env(a),y=env(b);return [cmp(y[0],x[1]),cmp(y[1],x[0])];}
const cert=([l,h])=>l===h?l:null;
const C={fixtures:0,nominalOpp:0,bothCertified:0,certifiedOpp:0,ambiguousEither:0,syncDisagreements:0,extremaMismatch:0};
let witness=null;
for(let state=0;state<65536;state++){
 let A=[],B=[];
 for(let j=0;j<4;j++){A.push(1+((state>>(4*j))&3));B.push(1+((state>>(4*j+2))&3));}
 const pick=(j)=>[[A[j],B[j]],[A[j+1],B[j+1]],[A[j+1],B[j]],[A[j],B[j+1]]];
 const synthetic=[pick(0),pick(2)],native=synthetic.map(x=>x.slice(0,2));
 const a=cmp(synthetic[1][2],synthetic[0][2]),b=cmp(native[1][0],native[0][0]);
 const d=signs(...native),s=signs(...synthetic);
 for (const [k,p] of [[d,native],[s,synthetic]]) {
  const values=p[0].flatMap(x=>p[1].map(y=>cmp(y,x)));
  if(Math.min(...values)!==k[0]||Math.max(...values)!==k[1])C.extremaMismatch++;
 }
 C.fixtures++;
 if(a*b<0){C.nominalOpp++;witness??={A,B,a,b,native_bounds:d,synthetic_bounds:s};}
 if(cert(d)===null||cert(s)===null)C.ambiguousEither++;
 else{C.bothCertified++;if(cert(d)*cert(s)<0)C.certifiedOpp++;}
 if(cmp(native[1][0],native[0][0])!==cmp(synthetic[1][0],synthetic[0][0]))C.syncDisagreements++;
}
if(C.extremaMismatch||C.certifiedOpp||C.syncDisagreements||!witness)throw Error('Échec du contrôle');
console.log(JSON.stringify({C,witness}));
