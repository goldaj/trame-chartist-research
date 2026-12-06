# D1-18 · RELAY

**53,41 % contre 54,52 % pour TWIN additif.** Le rang d’activité du jour ne devient pas plus informatif quand on enrichit le jeton avec quatre jours de persistance. Même 1 826 clôtures cibles 2017–21, cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif TWIN | 54,52 % | 0,247736 |
| Additif + moyenne et drapeau | 54,46 % | 0,247613 |
| RELAY, ordre réel | 53,41 % | 0,247562 |
| Témoin ordre permuté | 54,02 % | 0,247598 |
| Frugal, longueur terminale | 53,48 % | 0,247620 |

RELAY – additif : −1,11 point, IC mensuel apparié 95 % −2,90 à +0,73 points (2/5 années). RELAY – témoin ordre : −0,61 point (−2,27 à +1,12; 3/5). La baisse relative du Brier de 0,07 % contre TWIN reste descriptive. Aucun avantage directionnel confirmé, 70 % non atteint.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_18_RELAY.md) : `df4db93bb0570731bd9d3bdd2a1732231d837342`. Tests synthétiques : persistance connue, permutation conservant le rang terminal et la moyenne, annulation du jeton lorsque l’historique de volume manque, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.relay --data input --out daily18`. Aucun prix ou cas unitaire publié.

**Suite** : ne plus augmenter la mémoire de volume à court terme. Transposer l'alphabet des boucles H1 à des blocs du jour D1, comparer à la même syntaxe sans pile et aux mêmes symboles sans ordre, avec TWIN additif en référence.
