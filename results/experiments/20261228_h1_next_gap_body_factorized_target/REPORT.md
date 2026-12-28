# Factorisation du prochain token H+1 : mieux décrire le régime de contribution ne corrige pas la direction

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 évaluations causales et 2 oracles strictement diagnostiques, 729 fixtures de loi totale, TRAIN 8 756, deux DEV 1 460. La classe future G (corps dominant / égalité / gap dominant) est étiquette auxiliaire TRAIN ; la vraie classe future n'est lue que dans ORACLE-GROUP et pour compter la qualité de prévision, jamais dans les bras causaux.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 54,783 % | 57,266 % |
| REL-DIRECT | 55,369 % | 57,299 % |
| FULL-DIRECT | 54,516 % | 57,224 % |
| LAG-DIRECT | 55,091 % | 57,333 % |
| MIX-LAST | 54,783 % | 57,266 % |
| MIX-REL | 54,783 % | 57,266 % |
| MIX-FULL | 54,783 % | 57,266 % |
| MIX-LAG | 54,783 % | 57,266 % |
| ORACLE-GROUP | 54,849 % | 57,333 % |

TRAIN : groupes 8 215/14/527. DEV : 1 301/2/157 et 1 286/1/173. Les quatre distributions de groupe obtiennent exactement le taux de la classe majoritaire (89,110/88,082 %), pas une identification effective du régime rare. MIX-REL améliore marginalement le NLL du groupe face à MIX-LAST, MIX-FULL et MIX-LAG le dégradent. **Les quatre mélanges causaux reproduisent exactement LAST sur les 2 920 décisions** (54,783/57,266 %). MIX-FULL améliore marginalement le NLL directionnel 0,688662/0,682623 vs LAST 0,688975/0,682779, sans aucune réponse supplémentaire correcte. Même ORACLE-GROUP ne modifie qu'une décision par fenêtre, chacune réparée (54,849/57,333 % ; aucune borne de gain strictement positive), et n'est pas une prédiction. C'est la limite de cette conditionnelle G/LAST apprise, non un plafond pour toutes les factorisations ou le marché. REL-DIRECT reproduit la BA du pilote précédent, +10/+1 net mais bornes négatives ; aucun bras n'est promu.

Source pré-2022, CUT non apparié, réserve fermée, aucune sélection sur score ni publication de prix ou prévision individuelle.
