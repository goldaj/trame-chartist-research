# GRAM — Un quorum causal sépare accord et répétition
Sur **46 656 suites synthétiques** de six votes, deux sources distinctes doivent confirmer le même signe dans les trois derniers ticks disponibles. Un nouveau vote remplace le précédent de la même source ; deux votes confirmés ferment un token et sont consommés. Le code détecte exactement le **premier** quorum tel que défini par la fixture, sans le réécrire lors de 279 936 modifications de suffixe.

| Découpage | Faux premiers quorums | Quorums manqués | Premiers quorums décalés |
|---|---:|---:|---:|
| Événementiel par réception et source | 0 | 0 | 0 |
| Sans identité de source | 1 944 | 0 | 16 200 trop tôt |
| Trois ticks, frontières fixes | 0 | 3 240 | 5 832 trop tard |

Quand le premier vote est retenu jusqu’après les autres, traiter son horodatage d’observation comme disponibilité annonce un premier quorum prématuré sur **20 736 suites** (44,44 %). Le résultat mesure uniquement un effet de **découpage/identité**, en grande partie attendu par construction ; il ne valide pas un signal de marché. Suite : comparer à nombre égal de sources, d’origines et d’activations, avec décalage comme témoin. Une même donnée redistribuée ne constitue pas deux sources.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
