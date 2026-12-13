# Une clôture retrouvée contraint le trou, sans inventer le chemin

On renouvelle le [certificat de signe après une lacune](../20261211_valid_erasure_monotone_completion/REPORT.md), cette fois **avec une information réellement observable à la réouverture** : la différence entre le dernier prix valable et le premier prix retrouvé. Avant la réouverture, la différence est inconnue. Après, elle contraint la somme des deux incréments manquants de la fixture, sans identifier leur ordre.

Sur **19 683** chemins bruts, dédupliqués en **10 935** observations uniques (sept incréments visibles et cinq sommes possibles), le cumul permet **5 468** certificats de signe contre **440** sans cumul. Parmi les 440 communs, 352 sont disponibles plus tôt avec ce cumul. **4 688** certificats donnent aussi une date unique. Imputer zéro donnerait 3 870 passages, dont 3 392 sans preuve de la date et du signe au moment où le témoin l’affirme ; **42** permettent même une première borne de signe opposé. Ce décompte est exhaustif sur la fixture, pas une fréquence de marché.

Exemple : deux baisses, deux pas masqués de somme −1, puis deux nouvelles baisses. À la réouverture (4), on sait que le premier passage était baissier mais seulement qu'il a eu lieu en 3 ou 4. Le token est disponible en 4, pas en 3.

Énumération directe et états absorbants concordent ; 65 610 contrôles de préfixe et deux rejeux identiques. Limite majeure avant BTC : des directions ternaires de variation ne s’additionnent pas comme des prix. Travailler en incréments de prix additifs sur une même place et un même instrument, sans interpolation ni rescaling ex post ; à défaut d’une borne d’incrément qualifiée, le certificat de date ne s’applique pas. Pas de score ni ajout canonique.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py`.
