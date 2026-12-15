# D1 · EUR/USD pris à sa première diffusion ne relève pas TWIN

Export officiel [DEXUSEU, ALFRED](https://alfred.stlouisfed.org/series/downloaddata?seid=DEXUSEU), Observations, Initial Release Only, 261 millésimes proposés de 2017 à 2021 sélectionnés. **1 241** impressions numériques, **260** dates de diffusion, délai médian **5 jours calendaires** entre observation et première datation, maximum 10. Première utilisation au deuxième minuit UTC après millésime ; pas d’heure de réception affirmée. Sur 1 826 jours BTC Bitstamp, 1 806 ont une fenêtre disponible, 1 799 avec retard supplémentaire. Les origines non disponibles reviennent à TWIN.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Âge du dernier lot | 53,750 % | 41 / 54 |
| Âge + variation EUR/USD | 53,750 % | 41 / 54 |
| Âge + variation + rang | 53,402 % | 41 / 60 |
| Le tout retardé de sept jours | 54,088 % | 85 / 92 |

La variation EUR/USD seule ne change aucune direction face à l’âge. Le rang dégrade le taux de réussite et le Brier (0,248056 contre 0,247736 TWIN). Le retard a un Brier légèrement meilleur (0,247710) mais pas de gain directionnel ; IC95 mensuel [−1,842 ; +0,948] points vs TWIN. Contrôle UTC et mutation des valeurs indisponibles réussis. Aucun prix ou résultat individuel diffusé.

Rejouer au sein du corpus pré-2022 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/DEXUSEU_4.zip`. Empreinte du CSV intérieur et agrégats dans metrics.json. Réserve fermée.
