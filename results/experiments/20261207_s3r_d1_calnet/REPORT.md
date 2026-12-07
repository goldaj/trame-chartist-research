# D1-206 — CALNET : plus large et plus long n'est pas suffisant

Même information (trois marges de prédiction gelées), mêmes données et même cible. Comparaison de deux tailles et deux durées, à deux graines appariées, avec un ajustement linéaire et TWIN.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| Ridge de trois champs | 54,0883 % | 0,247764 | 36 |
| 20 paramètres, 30 étapes | 53,2337 % | 0,248252 | 176 |
| 20 paramètres, 120 étapes | 52,9209 % | 0,248401 | 211 |
| 160 paramètres, 30 étapes | 52,8787 % | 0,247874 | 339 |
| 160 paramètres, 120 étapes | 53,2854 % | 0,247939 | 264 |

Prolonger l'entraînement aide en point brut le grand décodeur (+0,407 point à largeur fixe) mais pas le petit (−0,313 point). Le grand à 120 étapes reste −1,235 point sous TWIN, IC95 % apparié [−2,907 ; +0,495], 13/56 mois utilisables devant TWIN. Aucun bras ne gagne sur TWIN en point brut ; aucun effet indépendant établi. On ne conclut pas pour des architectures ou données différentes.

1 826 clôtures 2017–21 ; fixture synthétique et masquage des labels test ; deux calculs CPU identiques (environ 3,45 s écoulées et 3,45 s CPU par premier passage complet, secondes indicatives). Protocole `11bda96ea1750bfd5b176fcdd3dcbec3a843d31d`. Code `research/s3r_d1/calnet_d1_206.py` ; `python -m research.s3r_d1.calnet_d1_206 --out daily206`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
