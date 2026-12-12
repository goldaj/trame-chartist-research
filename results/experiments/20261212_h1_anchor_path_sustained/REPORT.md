# H+1 : l'avantage de fin de bougie dépend du prix depuis lequel on décrit le chemin
Sur la cohorte canonique de 43 800 origines, CUT 55,714 % et CUT censuré à −5 min 54,340 %, soit **+1,375 point**. Les deux prédicteurs, leurs seuils et le label restent inchangés. Pour chaque trajet cible, dire « soutenu » quand les signes à +15,+30,+45 minutes concordent avec la clôture cible. Uniquement un classement a posteriori.

| Origine utilisée pour décrire le chemin, pas pour changer le label | Groupe | Heures | Contribution à l'écart de BA (points de la cohorte entière) |
|---|---|---:|---:|
| Clôture exacte | Soutenu | 24 212 | +2,254 |
| Clôture exacte | Non soutenu | 19 341 | −0,883 |
| Médiane des cinq clôtures M1 | Soutenu | 23 310 | −0,703 |
| Médiane des cinq clôtures M1 | Non soutenu (même signe cible) | 18 005 | +0,566 |
| Médiane des cinq clôtures M1 | Signe final du groupe opposé au canonique | 2 250 | +1,482 |

Les égalités contribuent au solde (+0,003 et +0,030 point) ; 2 fenêtres en chauffe non classées, contribution nulle. Aucune autre incohérence d'extrémité H1/M1 au-delà d'1 bp. En changeant uniquement la marque descriptive, la contribution « soutenue » passe de +2,254 à −0,703, et **5,14 % des heures** dont le signe final dépend de la marque fournissent plus que tout l'écart positif (+1,482 [ +1,356 ; +1,602 ]). Cela complète [ANCHORMARK](../20261206_s3r_exotic_anchormark/REPORT.md) et [BINANCEMARK](../20261206_s3r_exotic_binancemark/REPORT.md) : le résultat ne s'interprète pas comme un avantage général sur les mouvements soutenus quelle que soit la marque. Pas de preuve d'un rebond bid–ask sans transactions et milieu du carnet point-in-time. **Ces groupes utilisent le futur de la cible : jamais un filtre ou un candidat de prévision.**

Rejouer depuis le bac `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`, [lecteur M1](../20261212_h1_inside_ladder_fast_clock/check.py) renommé `m1_input.py` et ses dépendances, archives CUT et CENSOR épinglées SHA-256. Première invocation limitée aux dates 2018–21 ensuite étendue à toute la cohorte par gestion explicite des deux fenêtres en chauffe. Aucun changement de modèle, aucun label 2022–26.
