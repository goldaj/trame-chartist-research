# H1-618 REPRISEGAP — le retour apparent et son trou de cotation

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/reprisegap_h1.py) · [D1-532](../20261208_s3r_d1_reprise/REPORT.md)

Une annulation de corps n'est pas nécessairement un retour au premier niveau, puisque la seconde ouverture peut différer de la première clôture. L'alphabet compare la somme des corps au déplacement d'ouverture à clôture. Les fixtures couvrent les deux sens de divergence. La garde d'une heure et le test de mutation du futur restent effectifs.

Dans les **43 056** fenêtres ajustées, 6 989 portent un désaccord (16,2 %). Sur les 344 448 paires des fenêtres ajustées, qui se recouvrent, le critère effectif ajoute 3 688 retours et en retire 3 995. Le témoin tient fixes les nombres et quantités agrégées : seule l'association du désaccord au signe net change effectivement, sur 3 846 fenêtres, mais cela ne modifie **qu'une décision sur 43 800**.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Retours effectifs | 55,655 % | 0,245567 |
| Témoin circulaire | 55,652 % | 0,245567 |
| Marges et retour apparent | 55,652 % | 0,245567 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,060 point, IC mensuel 95 % [−0,227 ; +0,103]. Brier nominalement plus bas mais aucun gain de direction établi. La distinction reste sémantiquement réelle, pas prédictive dans ce décodeur. Rejoué deux fois à l'identique, agrégats et archive privée ; réserve fermée.
