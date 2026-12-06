# Cycle 18 · ECHO24 : analogues des jours précédents

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/591e20252301c82aaae74974c230a527d6ec5e7c/research/s3r_exotic/PROTOCOL_18_ECHO24.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. Les résultats des voisins font partie du **passé observable** de chaque origine, et le décodeur est toujours appris sur TRAIN. Un analogue n’entre que si l’issue de son heure suivante précède strictement l’origine prédite.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + heure UTC | 54,72 % | 0,247450 |
| + plus proche même heure | 54,68 % | **0,247391** |
| + top 1/3/7 même heure (primaire) | 54,55 % | 0,247483 |
| + top 1/3/7 décalé d’une demi-journée | 54,54 % | 0,247472 |

Primaire : −0,17 pp vs ancre (IC apparié mensuel [−0,46 ; +0,12]), +0,006 pp face au décalage [−0,26 ; +0,27]. Rien ne distingue la mémoire à même heure du contrôle. Couverture MONITOR de 17520 origines avec au moins un voisin, disponibilité moyenne de 27.96 voisins sur 28. Aucune exclusion ni promotion.

Contrats : exclusion de la cible récente, dates manquantes, tri de similarité et mutation du futur. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.echo24 --out exotic18` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas hors Git, aucune cible réservée ouverte.

**Suite** : ne pas multiplier les voisins. Tester une règle de réaction asymétrique à une variation de prix et à un retour vers le range, comparée à sa version symétrique sur toutes les mêmes origines.
