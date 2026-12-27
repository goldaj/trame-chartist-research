# J+1 · Transfert clôture/ancre : résultats

[Protocole avant calcul](PROTOCOL.md), H1 connu. 2919 TRAIN 2012–19, 731 MONITOR 2020/21, six bras verrouillés. Fixtures PASS, deux exécutions identiques, aucune réserve 2022–26.

| Bras | BA clôture | Accuracy | BA autre cible ancre (diagnostic) | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 56.908 % | 35.067 % | 0.000 | 0.000 | 0 / 0 |
| ANCHOR | 55.428 % | 54.856 % | 42.612 % | -1.933 | -5.461 | 98 / 113 |
| RESID | 45.712 % | 45.691 % | 65.420 % | -11.650 | -17.636 | 233 / 315 |
| CROSS | 57.362 % | 56.908 % | 35.067 % | 0.000 | 0.000 | 0 / 0 |
| DOM | 53.048 % | 50.342 % | 45.188 % | -4.314 | -7.332 | 70 / 118 |
| LAG | 51.111 % | 50.342 % | 50.293 % | -6.251 | -10.558 | 129 / 177 |

**Conclusion** : le phénomène de divergence des cibles réapparaît à J+1 : LAST 57,362 % sur la clôture contre 35,067 % sur le déplacement d'ancre, concordance brute des cibles 70,999 %. CROSS égale LAST sans aucun changement ; DOM et LAG font moins bien. **RESID fait 65,420 % sur l'autre cible seulement**, alors qu'il échoue sur notre cible officielle de clôture (45,712 %). Ce chiffre est un diagnostic préenregistré mais exploratoire, sans apprentissage spécifique à cette autre cible ni borne de promotion : ne pas le compter comme un 60 % atteint. Le score H1 RESID sur l'ancre était 32,407 %, donc pas de transport de cet effet. L'ancre est une moyenne log high/low (pas un prix tradable). La dissociation invite à séparer les objectifs de prédiction d'une trajectoire et de sa clôture ; aucune preuve de causalité microstructurelle. Ne pas retuner sur MONITOR, aucune promotion, aucun TWIN apparié.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont résultats par année. Aucun prix brut, poids ou résultat individuel publié.
