# ICE dollar index: distinguish cash close from futures settlement

**Metadata gate only.** An unlabeled `DXY` close cannot be assumed to be the settlement value of an ICE DX futures contract or aligned to a common 15:00 Eastern clock. The [dated ICE FX index methodology](https://www.ice.com/publicdocs/data/ICE_FX_Indexes_Methodology.pdf#page=8) says the 2021 DXY cash index published each second, used its last value as the close, and ended at 19:15 ET Monday–Thursday, 17:00 ET Friday. The [ICE futures product reference](https://www.ice.com/products/194/US-Dollar-Index-Futures.) instead describes settlement from electronic fills in the 14:59–15:00 ET window. The futures column below illustrates that documented rule; it does not attest the historical futures rule, settlement value, or receipt for any particular 2021 file.

| Local date | Cash close clock (UTC) | Nominal DX futures window end (UTC) | First UTC D1 grid time that can include cash close |
| --- | --- | --- | --- |
| Thu 2021-01-14 (EST) | Jan 15 00:15 | Jan 14 20:00 | Jan 16 00:00 |
| Thu 2021-03-18 (EDT) | Mar 18 23:15 | Mar 18 19:00 | Mar 19 00:00 |
| Fri 2021-03-19 (EDT) | Mar 19 21:00 | Mar 19 19:00 | Mar 20 00:00 |

Using the futures window end for a cash close would move Thursday labels 4 h 15 early, Friday 2 h early. In the January example this changes the first theoretically eligible UTC daily origin by one full day. Both are floor clocks before an actual provider file receipt. A [2015 ICE FAQ](https://www.ice.com/publicdocs/futures_us/ICE_Dollar_Index_FAQ.pdf#page=3) also described about 15-second spot updates versus the one-second cadence in the dated 2021 methodology; neither source establishes when a historical vendor feed changed.

For a real pilot, identify cash, dated futures, or independently reconstructed basket by source; reconstruct settlement/roll rules and receipts; compare settlement and later cash as separate features on identical available origins; control age, date/weekend, and use a major underlying spot quote as a redundancy control. No proprietary values or 2022–26 reserve were accessed. No BTC labels or forecast scores were computed.

```js
const rows=[
 ["2021-01-15T00:15Z","2021-01-14T20:00Z"],
 ["2021-03-18T23:15Z","2021-03-18T19:00Z"],
 ["2021-03-19T21:00Z","2021-03-19T19:00Z"]
];
console.log(rows.map(r=>{
 const [a,b]=r.map(Date.parse), D=86400000;
 return [(a-b)/3600000,...[a,b].map(t=>new Date(Math.ceil(t/D)*D).toISOString())];
}));
```
