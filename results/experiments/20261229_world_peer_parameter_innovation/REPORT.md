# J+1 · Innovation de paramètre des pairs : majorité retardée déguisée

[Protocole](PROTOCOL.md) fixé au commit `d098c5a9c53bc1ff6e2367ce9173183734f495b4`. 16 SHA, 512 mots, 3 584 préfixes, 64 triplets de vote ; 64 évaluations, deux replays identiques. Les 4 384 origines-cibles DEV sont quatre actifs × (365+731), et non 4 384 jours indépendants.

## Identité vérifiée avant le marché

Soit (p=f_1/(f_0+f_1)) où (f_y) est la fréquence lissée du **signe courant** conditionnellement à la classe suivante y. Seule la ligne du signe nouvellement observé est modifiée. Si la colonne précédente égale le signe courant, le rapport de cette ligne augmente ; sinon son numérateur reste fixe et son dénominateur augmente, donc il diminue. Quand la ligne est celle de 1, p suit cette variation ; pour la ligne 0, p varie en sens contraire. Par conséquent le signe de la différence est exactement le signe précédent, pour des masses positives. Les assertions rationnelles confirment l'identité sur les fixtures et sur les données, aucun signe nul. Le poids pourrait encore changer la majorité : il ne le fait **jamais** sur les 8 fenêtres DEV (0/4 384 discordances, zéro neutralité), constat empirique, non théorème général. MAX change pourtant 36/102 votes BTC et plus généralement de 37 à 107 dans d'autres couples.

## Résultats, BA %

| Cible/fenêtre | LAST | COUNT | PREV | INNOV | MAX | JOINT | DELAY | FLIP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51.005 | 51.968 | 51.289 | 51.005 | 51.005 | 50.625 | 51.005 | 52.332 |
| BTC 2020–2021 | 57.362 | 59.011 | 54.690 | 57.362 | 53.250 | 54.298 | 57.362 | 52.318 |
| ETH 2019–2019 | 56.510 | 53.396 | 55.229 | 56.510 | 56.199 | 52.298 | 56.510 | 57.687 |
| ETH 2020–2021 | 55.271 | 55.506 | 54.218 | 55.271 | 54.148 | 56.764 | 55.271 | 52.660 |
| XRP 2019–2019 | 58.100 | 56.689 | 58.718 | 58.100 | 58.100 | 58.228 | 58.100 | 58.100 |
| XRP 2020–2021 | 56.684 | 57.029 | 54.203 | 56.684 | 53.838 | 55.191 | 56.684 | 56.684 |
| LTC 2019–2019 | 53.709 | 54.332 | 51.134 | 53.709 | 53.709 | 54.332 | 53.709 | 49.009 |
| LTC 2020–2021 | 53.245 | 51.533 | 53.669 | 53.245 | 53.245 | 53.667 | 53.245 | 52.672 |

INNOV et DELAY reproduisent **exactement LAST** dans les huit fenêtres, alors que le code DELAY diffère de INNOV 205/419 fois pour BTC. Le comptage PREV conserve tous les degrés de majorité, contrairement à INNOV qui les réduit en deux classes. BTC 2020/21 : COUNT59,011 %, INNOV57,362 %, MAX53,250 % (55 réparations/111 nuisances, borne−8,506 pp vs COUNT), JOINT54,298 % (72/114, borne−7,855), PREV54,690 %. ETH JOINT56,764 % en 2020/21 mais borne négative vs LAST et COUNT, 2019 sous COUNT. LTC JOINT53,667 % donne une borne +0,604 pp vs COUNT récent, mais −1,361 vs LAST, −2,529 vs PREV et pas de confirmation 2019.

En conséquence, le signe pondéré de la mise à jour est ici un recodage de la majorité passée, pas un signal d'innovation indépendant. Ne pas réoptimiser ces poids sur ces lots. Aucun résultat à 60 % confirmé ; TWIN 56,317 % descriptif seulement. [Agrégats](metrics.json), [code](run.py) ; aucune donnée par cas, poids, réserve ni promotion.
