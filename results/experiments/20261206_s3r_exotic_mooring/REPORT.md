# Cycle 35 · MOORING : phases autour d'un niveau causal

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/ec3074e7bb3b128853db244dc298a927186c33df/research/s3r_exotic/PROTOCOL_35_MOORING.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un niveau médian est gelé avant chaque phase observée de 4, 16, 64 ou 256 heures. Les ratios encodent position, durée terminale, temps au-dessus/en dessous et fréquence de traversée. Le témoin conserve le niveau relatif final et l'histogramme, et inverse l'ordre du reste de la phase. Les quatre fenêtres sont intégralement raccordées sur toutes les origines scorées ; les cas d'archive incomplète sont neutralisés, non exclus.

| Année | Ancre | MOORING | Phase renversée | Frugal 4 h | Long 64/256 h |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,95 % | 53,89 % | 53,49 % | 53,74 % |
| 2018 | 56,66 % | 56,74 % | 56,57 % | 56,65 % | 56,92 % |
| 2019 | 55,60 % | 55,02 % | 55,20 % | 55,59 % | 55,57 % |
| 2020 | 56,00 % | 55,20 % | 55,09 % | 55,88 % | 55,38 % |
| 2021 | 53,63 % | 53,19 % | 52,91 % | 53,64 % | 53,17 % |
| Regroupé | 55,01 % | 54,84 % | 54,75 % | 55,00 % | 54,97 % |

**Résultat négatif.** La chronologie gagne ponctuellement +0,09 pp contre la phase renversée, positive quatre années sur cinq, mais IC95 [−0,02 ; +0,20] pp. Le primaire fait −0,17 pp face à l'ancre (IC [−0,46 ; +0,11]) et −0,16 pp face à la lecture frugale. Les critères préenregistrés ne passent pas. Ni score exploratoire de 60 % ni validation indépendante.

Vérifications : différence de durée sur fixture, conservation de l'histogramme, fenêtre longue manquante, échelle ×3 000, intervention future, parité avec l'ancre de SYLLABLE et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.mooring --out exotic35`. [Métriques et provenance](metrics.json) ; aucune donnée par cas publiée ni réserve ouverte.

**Suite :** représenter moins la durée et davantage la distribution spatiale : temps et volume historique par niveau de prix relatif au cours courant, avec un témoin qui désaligne causalement le volume des niveaux.
