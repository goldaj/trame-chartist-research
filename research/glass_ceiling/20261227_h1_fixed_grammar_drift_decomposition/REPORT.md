# Décomposition horaire de la dérive des grammaires fixes

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/8c94735992fb2368151c03c8058a1c9aff8ee53f/research/glass_ceiling/20261227_h1_fixed_grammar_drift_decomposition/PROTOCOL.md), 16 empreintes validées, 4335 TRAIN janvier–juin 2018. 3 fits et 12 diagnostics, quatre fixtures d'identité PASS. Transfert de l'identité J+1, aucun nouveau choix de règle. 

| TEST | n | LAST BA % | BAG BA % | WORD BA % |
|---|---:|---:|---:|---:|
| 2018Q3 | 2208 | 55.786 | 52.343 | 53.582 |
| 2018Q4 | 2208 | 56.794 | 54.706 | 54.553 |
| 2019AugSep | 1455 | 54.903 | 51.316 | 54.051 |
| 2019NovDec | 1455 | 57.119 | 54.415 | 51.698 |

| Contraste | Périodes | Variation gain pp | Composition pp | Association pp | Hors support pp | Cellules communes | Masse hors support A/B % |
|---|---|---:|---:|---:|---:|---:|---:|
| BAG vs LAST | 2018Q3→2019AugSep | -0.144 | -0.320 | 0.130 | 0.046 | 15 | 0.046 / 0.000 |
| BAG vs LAST | 2018Q4→2019NovDec | -0.616 | 0.155 | -0.771 | 0.000 | 14 | 0.000 / 0.000 |
| WORD vs LAST | 2018Q3→2019AugSep | 1.352 | 0.030 | 1.276 | 0.046 | 255 | 0.046 / 0.000 |
| WORD vs LAST | 2018Q4→2019NovDec | -3.179 | 0.090 | -3.270 | 0.000 | 252 | 0.220 / 0.205 |

## Interprétation

- Contrairement à J+1, LAST fixe dépasse 54 % dans les quatre périodes et aucune BAG/WORD ne le dépasse. L'orientation simple transporte mieux (description, pas estimation indépendante).
- Le vocabulaire WORD présente un support quasi complet : 255/256 cellules communes Q3→août/sept. 2019, 252/256 Q4→nov./déc. 2019. Masse hors support au plus 0,221 % ici, contre jusqu'à 35,350 % sur le diagnostic quotidien. **La variation de gain relatif persiste malgré un support presque complet** : WORD Q4→nov./déc. perd 3,179 pp de gain relatif, effet association −3,270 pp, composition +0,090, hors support net nul. WORD Q3→août/sept. association +1,276 pp sur variation +1,352.
- BAG Q3→août/sept. variation −0,144 pp, association +0,130, composition −0,320 et hors support +0,046. Q4→nov./déc. association −0,771 domine la variation −0,616. Un enrichissement de la grammaire qui ne change que les fréquences d'états ne suffit donc pas à expliquer les écarts.
- Décomposition symétrique exacte du gain à décisions constantes, identités vérifiées à 1e−12. Les termes reflètent des distributions empiriques rééquilibrées, pas des causes. Association par cellule peut changer du seul fait du bruit (nombre de cas/cellule non contrôlé) ; pas de test statistique d'une dérive réelle. Pas de promotion, CUT non apparié, réserve fermée. Aucun prix ou vecteur de décision publié. 
