# WORLD : NVIDIA, même heure locale mais pas même heure de marché UTC

Les quatre communiqués trimestriels publiés par NVIDIA en 2021 sont tous étiquetés **16 h 20 ET** par leur distributeur. L’acceptation SEC correspondante est enregistrée un peu plus tard, sans prouver une latence au récepteur. Les heures locales sont converties avec America/New_York, pas un décalage permanent.

| Date locale | Communiqué de NVIDIA distribué, UTC | 8-K SEC accepté, UTC | Première origine H1 après la minute (UTC) |
|---|---:|---:|---:|
| [24 février](https://www.globenewswire.com/news-release/2021/02/24/2181882/0/en/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2021.html) | 21 h 20 | [21:22:27](https://www.sec.gov/Archives/edgar/data/1045810/000104581021000007/0001045810-21-000007-index.html) | 22 h |
| [26 mai](https://www.globenewswire.com/news-release/2021/05/26/2236874/0/en/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2022.html) | 20 h 20 | [20:20:35](https://www.sec.gov/Archives/edgar/data/1045810/000104581021000063/0001045810-21-000063-index.htm) | 21 h |
| [18 août](https://www.globenewswire.com/news-release/2021/08/18/2283103/0/en/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2022.html) | 20 h 20 | [20:21:07](https://www.sec.gov/Archives/edgar/data/1045810/000104581021000128/0001045810-21-000128-index.htm) | 21 h |
| [17 novembre](https://www.globenewswire.com/news-release/2021/11/17/2336830/0/en/nvidia-announces-financial-results-for-third-quarter-fiscal-2022.html) | 21 h 20 | [21:20:59](https://www.sec.gov/Archives/edgar/data/1045810/000104581021000160/0001045810-21-000160-index.htm) | 22 h |

Avec UTC−5 appliqué toute l’année, on saute **une origine H1** pour chacune des deux éditions à l’heure d’été. En revanche le 8-K accepté et le communiqué tombent dans la même case des quatre grilles horaires ; garder la distinction au niveau minute et l’identité du même événement. Les conférences étaient annoncées à 17 h ET. Leur horaire prévu tombe sur la première origine horaire réutilisable pour le communiqué, mais une phrase prononcée à partir de cette heure ne peut pas être donnée au modèle à cette même origine. **Égalité d’étiquette horaire ne veut pas dire simultanéité ni même contenu.** Aucun décalage statistique déduit d'un reçu réel.

[Protocole](PROTOCOL.md), [conversion vérifiée](check.js) (`node check.js`), [métriques](metrics.json). Quatre cas et pas de score marché. Le [contrôle 10-Q de novembre](../20261215_world_nvda_earnings_edgar_clocks/REPORT.md) est une autre source : on ne propage pas ses champs au communiqué. Réserve fermée.
