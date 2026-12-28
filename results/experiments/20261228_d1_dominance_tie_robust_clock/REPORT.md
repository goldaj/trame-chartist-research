# J+1 — équilibre de dominance robuste aux ex æquo

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/commit/79fadc32a655c9c331c08dd5e5b7ef28014c6297). La première fixture à deux amplitudes n'a pas permis de distinguer les règles robustes ; corrigée avant score à trois amplitudes. 16 807 mots, 1 542 trajectoires de tokens diffèrent ROBUST/COARSE, 328 préfixes à B=T=0 avec suffisamment de signes, vérification des rangs moyens et causalité. Deux replays identiques en 10,555 s et 11,331 s. 457 fermetures retardées exactement. Total de fermetures ROBUST/COARSE/EXACT/SIGN/FIX4 : 458/500/514/584/909 sur le flux complet, y compris cap ; ne pas assimiler total à nombre de zéros certifiés.

| DEV | n | LAST | AGE | ROBUST | COARSE | EXACT | SIGN | CLOCK-LAG | FIX4 | TOKEN-LAG | Borne ROBUST vsLAST pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 44.059 | 51.687 | 44.059 | 45.536 | 42.993 | 48.359 | 48.298 | 49.324 | 1.845 |
| 2016 | 366 | 46.932 | 46.932 | 50.925 | 52.463 | 49.267 | 49.139 | 48.443 | 50.220 | 52.033 | -2.684 |
| 2017 | 365 | 46.597 | 46.597 | 49.949 | 47.764 | 50.408 | 50.191 | 49.949 | 51.527 | 50.978 | -2.651 |
| 2018 | 365 | 44.368 | 45.175 | 51.331 | 47.120 | 50.761 | 47.415 | 48.438 | 50.339 | 50.224 | 1.328 |
| 2019 | 365 | 51.005 | 51.919 | 55.161 | 48.063 | 47.169 | 51.587 | 49.461 | 51.554 | 55.128 | -1.992 |
| 2020–21 | 731 | 57.362 | 56.155 | 51.163 | 52.251 | 56.767 | 50.964 | 52.207 | 53.700 | 52.296 | -9.655 |

En 2015 et 2018, ROBUST bat LAST localement avec borne positive mais pas son inverse simple (55,941/55,632 %). En 2019, ROBUST 55,161 % dépasse COARSE et CLOCK-LAG avec bornes +1,909/+1,449 pp, mais pas LAST avec borne positive (−1,992). Le TOKEN-LAG a le même nombre de réparations et nuisances. En 2020–21, ROBUST **51,163 % contre LAST 57,362 %, 158R/197H**, borne −9,655 pp. EXACT a +14 réponses brutes (110R/96H) mais BA inférieure (56,767 %, borne −3,431) ; les bornes +1,402/+1,264 vs COARSE et CLOCK ne suffisent donc pas. Les codes ROBUST/COARSE diffèrent sur 327/731 origines, ROBUST/EXACT 281 ; ne pas confondre codes et frontières.

La direction LAST bascule avec la warm-up dans certaines ères ; aucun résultat ne justifie de sélectionner un témoin faible ou une amplitude de quantification a posteriori. 54 évaluations causales, aucun gain transporté ; ne pas retuner. CSV 2012–21 FNV vérifié, aucune réserve, prix/poids/cas non publiés. Rejouer `node run.js <CSV borné LF>`.
