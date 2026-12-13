const base=0.5452056249238236;
const samples={frugal:[123,147,0.5302949669892321],cross:[202,228,0.5283484720678582],wide:[266,316,0.5154651616025216],margins:[71,87,0.5359691263942539],permute:[162,221,0.511225229856553]};
for(const [name,[r,h,ba]] of Object.entries(samples)){
  const s=[];
  for(let n=-h;n<=r;n++){
    const up=r-h-n;
    if(up < -h||up>r)continue;
    if(Math.abs(base+n/(2*843)+up/(2*983)-ba)<1e-12)s.push([n,up,100*n/843,100*up/983]);
  }
  if(s.length!==1)throw Error('not unique');
  console.log(name,...s[0]);
}