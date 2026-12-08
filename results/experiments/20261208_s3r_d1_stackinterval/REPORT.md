# D1-598 STACKINTERVAL : garder l'incertitude d'ordre ne suffit pas à prévoir le jour suivant

Plutôt que choisir une chronologie intrabar absente des données, coder le centre et la largeur du nombre de paires compatibles. Les bornes sont exactes pour la grammaire de [D1-595](../20261208_s3r_d1_typedstack/REPORT.md), dont [D1-596](../20261208_s3r_d1_stackambiguity/REPORT.md) a mesuré l'ambiguïté. Le témoin à pile ou face suppose des conventions équiprobables, une hypothèse non observée.

| Bras | Direction J+1 équilibrée | Brier |
|---|---:|---:|
| Centre et largeur exacts | 53,817 % | 0,247786 |
| Bornes fournies par les deux conventions uniformes | 53,639 % | 0,247773 |
| Espérance et dispersion sous pile ou face | 53,800 % | 0,247771 |
| Centre exact seul | 53,699 % | 0,247776 |
| Marges seules | 53,597 % | 0,247772 |
| TWIN intact | 54,521 % | 0,247736 |

Sur les 1 826 jours, exact et uniforme changent 25 décisions l'un face à l'autre, et ajouter la largeur exacte en change 10 face au centre seul. Le gain de +0,178 point face aux ordres uniformes n'est pas établi, IC 95 % [−0,407 ; +0,708]. Face à TWIN l'écart vaut −0,703 point [−1,922 ; +0,507]. Coder honnêtement une fourchette règle ici un problème de représentation, sans gain directionnel mesuré. Ne pas traiter des valeurs intermédiaires comme une chronologie observée.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/stackinterval_d1.py). Rejeu : `python research/token_grammar/stackinterval_d1.py daily598/a` avec dépendances projet et BLAS mono-thread. Fixtures de bornes, masse des conventions et futur modifié, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, TWIN comparable. Aucun accès aux réserves ni marchés.
