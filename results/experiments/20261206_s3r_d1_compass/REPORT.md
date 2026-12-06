# TRAME D1-01 · COMPASS-D1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/7f9e2ad758b34728ea8cf5e4907ec2c33600fff4/research/s3r_d1/PROTOCOL_01_COMPASS_D1.md). Première campagne BTC/USD Bitstamp vers 70 % de précision équilibrée le jour suivant. Cible : hausse stricte entre deux clôtures quotidiennes UTC. D1 est distinct des expériences et du seuil de H1.

| Encodage | Précision directionnelle équilibrée | Brier |
|---|---:|---:|
| Constante | 50,00 % | 0,248829 |
| Quatre rangs quotidiens | 52,29 % | 0,247931 |
| Quatre rangs + jour de semaine | 51,38 % | 0,248525 |
| Rangs intrajournaliers avec heures mélangées | 52,47 % | 0,248186 |
| COMPASS-D1 : rangs intrajournaliers chronologiques | **53,52 %** | 0,248117 |

Sur 1 826 journées et cinq plis annuels 2017–21, COMPASS-D1 donne +2,14 points par rapport à la référence avec jour de semaine, mais celle-ci fait moins bien que les seuls rangs quotidiens. Face aux heures mélangées, le gain est de +1,05 point, IC apparié mensuel 95 % −0,55 à +2,68. Les cinq années vont dans le même sens face à ce témoin, mais la borne préspecifiée reste négative. Aucun gain attribué de façon établie à la chronologie des heures, et l’objectif de 70 % n’est pas atteint.

Même cache H1 vérifié, jours de 24 heures UTC, embargo de 20 jours, aucun accès aux cibles 2022 ou suivantes. Échelle des prix, absence d’heure, valeurs futures et préservation de l’ensemble des points sur fixtures; exécution et rejeu identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [Métriques et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.compass_d1 --out daily01`

**Suite possible D1-02 :** comparer un résumé d’un jour BTC en quatre blocs UTC de six heures à des blocs classés par variation, avec mêmes quatre retours, une référence D1 sans séquence et les mêmes jours d’évaluation. Tester séparément l’ordre et la structure relative, sans réutiliser les métriques H1 comme référence D1.
