# Excursions fermées et direction BTC à H+1

**Pas de gain.** Le comptage d'excursions terminées selon leur amplitude ne bat ni CUT ni la permutation interne, sur les mêmes 17 520 heures en 2020/21. Le résidu de variation est un alias de l'amplitude fermée, vérifié par conservation de la variation comme prévu avant l'ajustement, et n'est pas ajouté une deuxième fois.

| Variante | BA | 2020 | 2021 | Corrections / erreurs contre CUT |
|---|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | — |
| Statiques | 54,872 % | 56,434 % | 53,351 % | 322 / 409 |
| Excursions réelles | 54,899 % | 56,449 % | 53,393 % | 394 / 476 |
| Excursions permutées | 54,945 % | 56,344 % | 53,584 % | 361 / 436 |

Réel − CUT : −0,409 point, IC bloc UTC journalier 95 % [−0,750 ; −0,073]. Réel − statiques : +0,027 point [−0,168 ; +0,237]. Le témoin permuté ne remet pas en cause CUT et n'indique pas de bénéfice de l'ordre retenu. 26 277 heures TRAIN ; aucune heure MONITOR exclue ; les étiquettes reconstruites depuis les clôtures correspondent toutes à la banque. Ce résultat porte sur cette règle à quatre extrémités, pas sur tous les découpages par excursions. Aucune promotion ni retouche sur ces dates. Réserve fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Empreintes avant calcul : protocole `09f386baa6e07ef6c9d754a8f8111abde3fbd4f2faa2f5314c88308f10fc4fd9` et code `5ecd69a33862150590af6be3e2397b8b51cec9758bfde02aac34ed9088b558a8`. Fichiers source annuels 2017–21 ; banque identifiée et vérifiée par le code. Données et prédictions privées non publiées.
