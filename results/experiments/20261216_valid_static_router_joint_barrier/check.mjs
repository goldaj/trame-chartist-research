export function audit(src) {
 const tol=1e-12;
 return Object.fromEntries(["H1","D1"].map(h=>{
 const multiplier=h==="H1"?2000:0;
 const arms=Object.entries(src).filter(([k])=>k.startsWith(h)).map(([arm,v])=>{
 const {gain:ba,brierGain:brier}=v.yearSet[1];return {arm,ba,brier,value:ba+multiplier*brier};});
 const upper=Math.max(...arms.map(x=>x.value));
 if(upper>tol)throw Error("certificate failed "+h);
 return [h,{multiplier,arms,max_non_reference:upper,max_with_reference:Math.max(0,upper),ties_nonreference:arms.filter(x=>Math.abs(x.value)<tol).map(x=>x.arm)}];
 }));
}
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const b=Buffer.from(readFileSync(process.argv[2],"utf8").trimEnd()+"\n");
if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!=="260be02a7b088e9ae240273f772866a48cc460bf")throw Error("wrong parent metrics");
console.log(JSON.stringify(audit(JSON.parse(b)),null,2));
