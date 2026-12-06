# Cycle 49 · TALON : ordre et âge des vrais extrêmes

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/17078dbd215e53f57ec0f597a6adbcfaf405824f/research/s3r_exotic/PROTOCOL_49_TALON.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Le token encode l'âge du dernier haut et du dernier bas M1 sur 5/10/20/40 minutes, leur ordre et la position actuelle dans la fourchette. Deux extrêmes à la même minute ne produisent pas d'ordre. Le témoin à ouvertures/clôtures se prive des vrais extrêmes intraminute, celui à permutation circulaire conserve les extrêmes mais change leurs positions.

| Année | Ancre | PIVOT | WICK | TALON | Ouvertures/clôtures | Extrêmes décalés |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,71 % | 53,76 % | 53,79 % | 54,09 % |
| 2018 | 56,66 % | 57,23 % | 57,31 % | 55,82 % | 55,92 % | 56,13 % |
| 2019 | 55,60 % | 57,19 % | 57,21 % | 56,98 % | 56,99 % | 57,07 % |
| 2020 | 56,00 % | 56,58 % | 56,62 % | 56,47 % | 56,64 % | 56,82 % |
| 2021 | 53,63 % | 53,55 % | 53,64 % | 53,47 % | 53,43 % | 53,35 % |
| Regroupé | 55,01 % | 55,54 % | 55,64 % | 55,23 % | 55,29 % | 55,42 % |

**Résultat négatif.** TALON est à −0,31 pp face à PIVOT et −0,19 pp face aux extrêmes décalés. Il ne bat chacun des trois témoins qu'une année sur cinq. WICK reste le meilleur (TALON à −0,41 pp ; IC95 apparié [−0,78 ; −0,03]) point descriptif de ce tableau sans preuve indépendante. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : égalités départagées par le dernier point, ordre inconnu si même minute, rotation conservant la fourchette, inversion des prix, données OHLC invalides, futur ignoré, parité avec WICK et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.talon --out exotic49`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** à la cinquantième expérience, vérifier si les grammaires les plus différentes se corrigent mutuellement avec un mélange entraîné uniquement sur les prédictions historiques d'années antérieures. Tester le mélange simple et une référence frugale, sans relire de nouvelles cibles.
