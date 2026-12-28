# Diffusion par bloc du contexte riche H+1

Préenregistrement `29cebbbe8f2eb9c2092446ab5e78fad3f16685ec`, 504 fixtures kernel, 16 SHA, 8726 TRAIN 2018, deux fenêtres 1430 DEV, 6/6 BA anciennes reproduites, 14 évaluations. λ=.5 fixé; HISTORY diffuse sept signes anciens, CANDLE diffuse attributs bougie, BOTH-LOCK les onze autres bits hors dernier signe, BOTH tous douze. 

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST | Borne delta BA pp |
|---|---:|---:|---:|---:|
| LAST | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| LOOKUP | 51.055 | 53.070 | -65 / -56 | -6.584 / -6.656 |
| HISTORY | 54.286 | 56.171 | -13 / -10 | -2.351 / -2.099 |
| CANDLE | 52.074 | 53.927 | -44 / -42 | -5.154 / -4.966 |
| BOTH-LOCK | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| BOTH | 55.597 | 57.072 | 6 / 3 | -0.718 / -0.769 |
| HISTORY-REV | 55.636 | 56.523 | 6 / -5 | -1.049 / -1.943 |

HISTORY perd 13/10 bonnes réponses nettes, CANDLE 44/42. HISTORY-REV fait +6/−5 par rapport à LAST, rivalise avec l'ordre réel. BOTH-LOCK exact LAST, déjà certifié sur tout cube; BOTH gagne nominalement 6/3 sans borne positive. NLL LOOKUP1,34869/1,34954→HISTORY .69332/.68558, CANDLE .71298/.70757, BOTH-LOCK .68764/.68238. Le lissage de tous les blocs est utile à la calibration, le lissage partiel ne fournit pas une nouvelle règle directionnelle robuste. Ne pas retoucher λ sur ces cohortes explorées; pas de promotion, CUT non apparié, réserve fermée, Bitstamp historique préexistant recherche non commerciale. Code et agrégats uniquement. Rejouer `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code.