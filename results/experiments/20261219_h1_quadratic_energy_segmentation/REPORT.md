# Hourly energy-clock tokens lose to a simple five-minute cut

[Protocol frozen](PROTOCOL.md) at `0d583dc89108d818ae791ae3e11ab64922b3124c`. Official Binance 1m checksums matched; 733 fit origins in August and 719 DEV in September 2019, same frozen Bitstamp labels across arms. One boundary origin excluded by the preset split. The energy grammar emits about **9.74** completed pieces/hour, against 12 fixed-width pieces; the finite causal prefix fixture passes.

| H+1 DEV | Balanced accuracy | Reference repairs / harms | Lower paired gain against CUT |
|---|---:|---:|---:|
| CUT | 54.997% | 0 / 0 | 0.000 pp |
| Static base | 55.813% | 28 / 20 | −0.655 pp |
| Fixed five-minute | 56.618% | 40 / 26 | −0.147 pp |
| Energy clock | 54.549% | 102 / 96 | −3.612 pp |
| Energy clock after within-hour permutation | 54.451% | 102 / 97 | −3.331 pp |

Adaptive loses **2.068 points** to fixed width. It beats its own order permutation by only **0.098 point** with paired lower **−2.338**. Fixed width is the strongest point estimate but also has a negative lower bound versus CUT. Nothing promoted or retuned. Note that raw repairs minus harms is not the balanced accuracy difference when the target class counts differ.

Recreate using the same two official bounded [Binance public-data](https://github.com/binance/binance-public-data#k-lines) ZIPs (BTCUSDT 1m monthly 2019-08 and 2019-09) and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive_dir> <hourly_bank.npz>`. [Aggregates](output.json) matched across two runs. Source SHA-256 `16d9dfece2174810edd74ff89470b19c0eb71ed3b9897e174d484f89d06aecf3`; output `5d53986b1525e2ca0910495f94800e595113e76e65e944e25d4b32f35394805c`. No 2020/21 MONITOR scoring or reserve access.
