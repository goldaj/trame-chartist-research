# Les retours de motifs de bougies n'améliorent pas la cible ETH/USD
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 715 dates TRAIN, 731 exploratoires appariées. Sur 729 fixtures, 240 ont des distances différentes avec le même contenu et le même suffixe.
| Méthode | Exactitude équilibrée |
|---|---:|
| Contenu sans distance | 52,47 % |
| Distance de récurrence | 49,19 % |
| Permutation, suffixe conservé | 47,46 % |
| Persistance avec le même retard | 50,13 % |

La distance bat le placebo en point (+1,73), sans écart établi (borne −1,52), et perd même face au contenu plus simple (−3,27 points ; borne −6,43). **Ne pas confondre battre une permutation et améliorer la référence.** Cible ETH/USD, sans aucune inférence BTC ou rendement. Aucune réserve ni promotion. Double rejeu identique : `d8f171e9accd98b7faf360b887f65be32df57b5b3689889f11f1d99a84b6741e` ; `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py ETH_2018_19 ETH_2020_21`.