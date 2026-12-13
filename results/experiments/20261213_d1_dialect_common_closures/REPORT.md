# J+1 — choisir le dialecte aide un peu face aux coupes fixes, pas face à TWIN

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [DIALECTCARRY](../20261209_s3r_d1_dialectcarry/REPORT.md)

**299 jours TRAIN et 172 jours MONITOR** où les deux clauses possibles ferment. Tous les bras reçoivent le mode choisi par la veille comme entrée ; le mode dynamique choisit la clause d'accord sur **54/172** jours. Les autres dates conservent exactement TWIN.

| Bras | Même support de 172 jours | 1 826 jours avec repli |
|---|---:|---:|
| TWIN | 55,289 % | 54,521 % |
| Frontière dynamique | 48,013 % | 53,826 % |
| Accord fixe | 46,398 % | 53,741 % |
| Désaccord fixe | 46,312 % | 53,664 % |
| Les deux frontières (plus de champs) | 45,455 % | 53,639 % |

La frontière dynamique apporte un écart nominal contre les deux témoins fixes, mais **11 corrections pour 24 dégradations** face à TWIN. La différence ne suffit pas à démontrer que la sélection de frontière aide à J+1 ; à couverture strictement égale, aucun bras ne bat le repère. Ce contrôle compare le contenu sur les doubles fermetures, pas l’effet de ne prendre une décision que lorsque la seule clause dynamique ferme. Pas de nouvel ajustement sur les 172 dates. Deux répliques exactes des ajustements, précontrôle UTC réussi, réserve fermée.