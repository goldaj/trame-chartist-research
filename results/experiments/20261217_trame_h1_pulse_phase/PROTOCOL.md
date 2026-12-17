# H+1 pulse grammar: phase of the largest packet

Frozen before execution on 17 December 2026 UTC. Hypothesis: the direction of the strongest signed five-minute packet may interact with whether it occurred early, middle or late in the completed hour. This tests where the strongest movement occurred, not whether removing that packet helps.

- Inputs and forecast origins: use the same frozen Bitstamp USD M1 2020/2021 and same exact hashed private CUT comparison source as the [leave-one-packet study](../20261217_trame_h1_packet_burst_leave_one/PROTOCOL.md). All times before 2022; use the last wholly finished hour only.
- Each completed hour splits into the same twelve nonoverlapping five-minute packets. Largest is the earliest packet maximizing absolute signed log-return. Bucket index into 0–3, 4–7, 8–11. Token primary is (hour sign, largest packet sign, bucket). Control is the same without bucket; secondary clock inversion is not tested. No model or parameter is chosen on MONITOR.
- Train the same direction-weighted token/CUT vote on 2020 (min group size 32, no fit on MONITOR). Compare CUT, control and single fixed primary on the same 2021 origins. Record BA, both halves, repairs, harms and same 1,000 UTC-week draws. Retain the timing hypothesis for replication only if both half-years gain and the paired interval excludes zero; no use of reserve or trading.
