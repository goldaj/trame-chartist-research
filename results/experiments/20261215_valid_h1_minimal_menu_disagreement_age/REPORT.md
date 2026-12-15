# VALID H+1 — L’âge du désaccord ne qualifie aucune bascule

Après avoir resserré le menu à CUT, aligned, shift12 et Mouvement, j’ai testé une règle simple : compter combien d’experts contestent CUT, puis regarder depuis combien de temps il y a un désaccord. La règle est apprise sur 2020 et appliquée sans retouche aux mêmes **8 760 heures de 2021**.

| Variante | Cellules avec au moins 75 heures TRAIN | Cellules autorisées à basculer | Précision équilibrée 2021 |
|---|---:|---:|---:|
| CUT | — | — | 53,81 % |
| Nombre de votes opposés et sens de CUT | 6/6 | 0 | 53,81 % |
| Ajout de l’âge du désaccord | 10/18 | 0 | 53,81 % |

Deux cellules avec l’âge avaient un gain TRAIN positif, mais ne comptaient que **38 et 42 heures**. Aucune cellule suffisamment observée ne justifiait une correction. Le score inchangé correspond à un **repli complet sur CUT** : zéro bascule, réparation ou dégradation constatée, et non à une validation du routeur. Le plafond de la porte active est le même score faute de couverture. Remplacer toutes les étiquettes de 2021 ne change aucune décision d’admission.

Le plafond oracle du petit menu décrit des corrections possibles avec les réponses, pas une méthode pour les reconnaître. Ce test n’établit pas l’utilité de découper finement la durée des désaccords ; il montre comment ce découpage réduit le nombre d’exemples par cas. Une autre voie à tester est un partage statistique entre âges, sans assouplir ici le minimum après coup. Ni réserve ouverte ni résultat financier.

[Protocole avant apprentissage](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Scripts et panel parent](../20261215_valid_h1_cross_family_oracle/REPORT.md).
