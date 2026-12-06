# Cycle 58 · COMPASS : s'orienter avec les jours précédents

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/66b0391394af71c6b078c38495250084b176c6fd/research/s3r_exotic/PROTOCOL_58_COMPASS.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un token compare le rendement et le volume de l'heure courante à des références de même heure UTC sur 7 et 28 jours, sous forme de rangs ou ratios. Les témoins utilisent autant d'observations mais avec un décalage d'heure dans le passé. Les paramètres de base, la cible et la population scorée restent ceux de CUT.

| Année | Ancre | PIVOT | CUT | Même heure | Même heure / 7 j | −6 h | −12 h |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,63 % | 53,88 % | 53,86 % | 54,04 % | 53,71 % |
| 2018 | 56,66 % | 57,23 % | 57,29 % | 57,08 % | 56,83 % | 57,13 % | 57,16 % |
| 2019 | 55,60 % | 57,19 % | 57,28 % | 56,98 % | 57,05 % | 57,22 % | 57,20 % |
| 2020 | 56,00 % | 56,58 % | 56,83 % | 56,21 % | 56,44 % | 56,13 % | 56,44 % |
| 2021 | 53,63 % | 53,55 % | 53,81 % | 52,99 % | 53,02 % | 52,93 % | 53,13 % |
| Regroupé | 55,01 % | 55,54 % | 55,71 % | 55,39 % | 55,39 % | 55,45 % | 55,48 % |

**Résultat négatif.** La référence de même heure perd −0,33 pp face à CUT (IC95 apparié [−0,62 ; −0,03]), baisse sur quatre années sur cinq. Ni raccourcir la référence à sept jours ni décaler les références ne répare cette famille de token. Ce n'est pas une réfutation de l'information fournie par l'heure UTC dans l'ancre : ici l'hypothèse portait sur le caractère anormal de l'heure par rapport aux précédentes journées. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : référence et heure précédente exactes, trou et volume nul neutralisés, échelle des prix et volumes, futur ignoré, parité avec FOLD pour les bras inchangés, deux replays identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.compass --out exotic58`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** essayer un autre contexte de marché : compression et libération de la fourchette M1, avec niveaux préétablis avant la dernière portion observée et témoins qui dissocient le niveau et l'amplitude.
