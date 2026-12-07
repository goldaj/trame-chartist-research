# H1-398 VOTELIMIT — les désaccords des sept bras ne suffisent pas à 60 %

[Protocole](../../../research/s3r_exotic/PROTOCOL_398_VOTELIMIT.md) · [Code](../../../research/token_grammar/votelimit_h1.py) · [Mesures](metrics.json)

| Bras contre CUT | Cas en désaccord | Erreurs CUT corrigeables | Borne oracle | Basculement systématique |
|---|---:|---:|---:|---:|
| Au moins 1 des 7 | 1 821 | 889 | 57,753 % | 55,634 % |
| Au moins 2 | 451 | 211 | 56,202 % | 55,657 % |
| Au moins 3 | 57 | 21 | 55,762 % | 55,680 % |
| Au moins 4 | 19 | 7 | 55,730 % | 55,703 % |
| Les 7 | 0 | 0 | 55,714 % | 55,714 % |

Sur les 43 800 origines, même une sélection qui connaîtrait le futur ne franchirait pas 60 % **si elle est restreinte à choisir parmi CUT et ces sept décisions binaires existantes**. Il manque 2,247 points au-delà de leur ensemble de désaccords. Ce n'est pas une borne pour une fusion de probabilités sans cette restriction de décision, une nouvelle grammaire ou un autre modèle. L'oracle n'est jamais utilisé pour prévoir un cas. À très court terme, éviter de régler encore les poids de ces mêmes choix binaires ; viser des capteurs et décodeurs qui apportent de nouveaux désaccords reproductibles.

Fixtures de pondération par classe et monotonie, deux relectures CPU identiques. Aucun fit, scores de prévision nouveaux ou accès à la réserve.
