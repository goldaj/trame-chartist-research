# J+1 — Le trou contigu couvre des erreurs, mais l’ordre réel ne les cible pas mieux

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle, 365 jours 2021 | Coupes M1 / H1 | Erreurs TWIN M1 / H1 accessibles |
|---|---:|---:|
| Suppression d’un seul symbole | 305 / 292 | 132 / 127 |
| Trou contigu | 175 / 146 | **80 / 60** |
| Sous-ensemble arbitraire | 168 / 135 | 79 / 57 |
| Trou contigu sur mot permuté | 184 / 148 | **83 / 67** |

À neuf lettres exactement, l’ordre réel couvre **42 erreurs M1** contre **45,40** attendues conditionnellement au même histogramme ; à H1, **21** contre **22,50**. Ces espérances exactes ne sont pas un test de significativité, mais le pilote ne montre pas de ciblage supplémentaire par l’ordre réel. À la première coupe, les deux résolutions coïncident sur le **jour** dans 70 cas (pas au même instant), et leur union en couvre 251. Oracle de choix parfait sur l’union : **86,307 %** sur ce lot, soit 112 erreurs à portée ; **pas un score**. TWIN seul **55,698 %** sur la même année. Plafond de l’intersection 63,346 % ; l’exigence de deux résolutions réduit mécaniquement le nombre d’erreurs accessibles et peut aussi réduire les dommages, non mesurés ici.

Précontrôle de minuit UTC passé. 363 fenêtres complètes communes, deux hors support (aucune correction). M1 s’arrête cinq minutes avant l’origine et H1 n’utilise que des heures closes à l’origine ou avant. La comparaison de résolution est aussi une différence de durée du passé regardé ; les témoins d’ordre sont comparés **au sein** de chaque résolution. Deux relectures concordantes, aucun fit, aucun prix ou résultat individuel publié, réserve intacte. Rejouer : `python run.py ARCHIVE_M1_2021 ARCHIVE_TWIN`.
