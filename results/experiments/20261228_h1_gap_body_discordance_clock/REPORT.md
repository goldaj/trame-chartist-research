# Opposition écart/corps H+1 : la magnitude ne transporte pas le signal

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 archives SHA-256 vérifiées, 8740 TRAIN, deux DEV de 1 444 heures. 20 évaluations, 295245 tests de mode et 1476225 contrôles de préfixe et reflet (deux propriétés chacun), 3264 durées de clôture décalées exactement, reset aux trous.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55,058 % | 56,932 % |
| AGE | 55,058 % | 56,932 % |
| LENGTH | 55,058 % | 56,932 % |
| EMIT | 55,058 % | 56,932 % |
| DYNAMIC | 54,640 % | 56,363 % |
| SIGN-ONLY | 55,484 % | 57,214 % |
| LAG-GAP | 55,722 % | 56,048 % |
| FIX4 | 55,058 % | 56,932 % |
| CLOCK-LAG | 55,567 % | 56,361 % |
| TOKEN-LAG | 53,502 % | 56,937 % |

DYNAMIC 422/408 clôtures (377/357 déclencheurs stricts), SIGN-ONLY 323/305, LAG-GAP 414/387, FIX4 361/361, CLOCK-LAG 422/407 ; le compte sur la fenêtre découpée peut différer d'une unité sans contredire l'égalité des durées globales. La composition dynamique diffère sur 1 139/1 179 heures par rapport au témoin à signes, 765/785 face au calendrier retardé. Pourtant DYNAMIC recule vs LAST, −4/−8 bonnes réponses nettes, bornes −1,288/−1,267 pp. SIGN-ONLY +6/+4 bonnes réponses nettes, 55,484/57,214 % vs LAST 55,058/56,932 %, bornes −0,299/−0,370 pp. Le témoin LAG-GAP gagne davantage dans la première fenêtre (+8) et perd dans la seconde (−13). AGE/LENGTH/EMIT/FIX4 reproduisent exactement LAST sur les deux fenêtres. Aucun gain transporté et confirmé, pas d'attribution au moment de frontière. Les noms historiques BORDER_MIRROR et BORDER_ANTI du JSON correspondent ici à DYNAMIC/SIGN-ONLY et DYNAMIC/LAG-GAP.

Cohortes exploratoires déjà utilisées ; CUT non apparié, réserve fermée, pas de retune, aucune publication de données brutes, poids ou vecteurs.
