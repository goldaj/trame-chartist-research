# H1-624 GAPDIALECT — choisir entre deux alphabets avant le segment

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/gapdialect_h1.py)

La première demi-fenêtre décide de décrire la suivante via les corps ou les écarts entre ouverture et clôture précédente. Deux antécédents de mêmes sommes mais d'ordre différent déclenchent des alphabets distincts. Muter le segment à lire ne change pas la décision du parseur. Le témoin à même nombre de champs décide depuis les quatre plus anciennes bougies plutôt que huit.

Le candidat lit les raccords dans 25 341 des 43 056 fenêtres ajustées (58,9 %). Il choisit un autre alphabet que le témoin dans 10 821 fenêtres ; les mots diffèrent dans 10 769 et **543 décisions** changent.

| Bras | Précision équilibrée |
|---|---:|
| Routage par huit bougies | 55,584 % |
| Routage par quatre | 55,576 % |
| Deux alphabets sans routage | 55,610 % |
| Corps seuls | 55,647 % |
| Raccords seuls | 55,659 % |
| CUT | 55,714 % |

Contre CUT, −0,130 point, IC mensuel 95 % [−0,262 ; +0,016]. Brier 0,245664 contre 0,245642 CUT. Le routage modifie de vraies décisions mais ne fait pas mieux que les versions fixes. Ce résultat porte sur les cotations Bitstamp de cette cohorte, pas sur la transférabilité des raccords. Deux replays exacts, réserve fermée.
