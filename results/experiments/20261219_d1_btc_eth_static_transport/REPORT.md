# The 2019 BTC→ETH lift does not transport to 2020/21

[Protocol frozen](PROTOCOL.md) at `f6e11094974f8601e14cb40adc98bad3edb86b4f`. Exactly the original 356 fit origins per native/source model; no 2019 or later fitting. Verified the prior exploratory **59.647%** BTC→ETH static score in 2019, then replayed the unchanged three-feature model and controls over 731 later ETH target closes.

| ETH J+1 | ETH-trained static | BTC-trained static | Difference, pp | Persistence |
|---|---:|---:|---:|---:|
| 2020, 366 closes | 55.242% | 54.609% | −0.633 | 44.573% |
| 2021, 365 closes | 53.372% | 52.491% | −0.881 | 45.190% |
| Pooled | 54.314% | 53.556% | −0.758 | 44.881% |

The transferred model loses both years, with pooled paired lower bound **−3.232 points**. It counted **73 repairs and 66 harms**, but the improvement in raw counts came with a decline in balanced accuracy (up/down class weights differ). The unconditional DOWN control is 50% balanced. Do **not** promote or retune this transfer on the later years. The 2019 result was a genuinely positive historical comparison but did not replicate. No BTC target changed and no 2022–26 reserve data was used.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <base_btc_2018_19_dir> <base_eth_2018_19_dir> <daily_bank.npz> <eth_2020_21_dir>`. Later ETH sources were exact date-bounded official Bitstamp OHLC requests (366 days in 2020, 365 in 2021), hashes in the [byte-identical aggregate outputs](output.json). Source SHA-256 `2356156b2cf872411897e3183832c7753e44496ba2f6691fa8b471ef520e3c9b`; output `51466a1b74fbc47baa6b9ac93cbdf424ab1591f23ed0a1195de974b2ef7a7abb`.
