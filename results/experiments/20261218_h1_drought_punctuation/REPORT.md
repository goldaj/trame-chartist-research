# Ponctuation de marché par interruption d'activité, BTC H+1

**Pas de gain.** À protocole figé et sur les mêmes 17 520 heures BTC 2020/21, le retour d'activité après des minutes à volume nul fait moins bien que CUT, les seules statistiques statiques et le témoin qui désaligne les pauses des rendements.

| Variante | BA | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | — |
| Statiques | 54,967 % | 56,489 % | 53,459 % | 230 / 299 |
| Ponctuation réelle | 54,936 % | 56,477 % | 53,406 % | 251 / 326 |
| Ponctuation désalignée | 54,958 % | 56,496 % | 53,431 % | 262 / 334 |

L'écart réel − CUT est −0,372 point, IC bloc UTC journalier 95 % [−0,636 ; −0,116] ; par rapport aux mêmes statiques, −0,031 point [−0,152 ; +0,076]. Une pause apparaît dans la dernière heure pour 2 539 origines de 2020 et 1 724 de 2021. L'étiquette reconstruite à partir des deux clôtures correspond exactement à la banque sur MONITOR. Ce test n'établit rien sur un carnet d'ordres, sur les autres plateformes ou sur J+1. Pas de promotion ni de retouche des fenêtres ; réserve fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Entrées minute Bitstamp annuelles déjà gelées ; banque identifiée et vérifiée par le code. SHA256 avant calcul : protocole `b7efda97a8811498db2b7bbc11a477c6f2addfa737391d44679d21ad59bca941` et code `ade0ba1c6a86792ed39fd9813952b219ed95b4ac47f2e279cf80f5cf5d4d3847`. Les données et prédictions privées ne sont pas publiées.
