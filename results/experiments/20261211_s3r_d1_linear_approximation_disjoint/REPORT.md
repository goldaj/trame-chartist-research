# D1-1193 · Désaccord des approximations linéaires

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/linear_approximation_disjoint_d1_1193.py). Port [H1-1294](../20261211_s3r_exotic_linear_approximation_disjoint/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes, fin des entrées à t−2 jours, embargo 20 jours, précontrôle de minuit et deux calculs identiques.

- **Zéro fermeture** TRAIN et MONITOR lorsque les deux approximations emploient le même nombre de tronçons mais n'ont pas de coupe commune. Aucun ajustement ; les 54,521 % correspondent à TWIN inchangé.
- Distinguer les nombres de tronçons est possible (647 fermetures TRAIN long). Le témoin obtient **53,605 %** contre TWIN 54,521 % sur 1 826 jours ; Brier 0,247567 contre 0,247736. « Tout désaccord » produit exactement les mêmes probabilités sur MONITOR pour les trois fenêtres ; c'est un alias dans ce lot.

[Métriques](metrics.json). Réserve fermée ; aucun candidat promu.
