# Transfert multi-actifs du filtre latent COUNT

[Protocole](PROTOCOL.md) gelé au commit deb53f9b14774fad33e799549c66483e3f49b79c. 99 rejeux, fixtures PASS et 16 hashes, même calendrier. Premier essai interrompu sans sortie de métriques par variable de cohorte masquée par nom de modèle ; correction de nom seulement, seconde exécution PASS et reprise de sortie complète avec même code/graines. BA en %.

| Cible/fenêtre | LAST | FULL | OLD | NEW | SOFT0 | SOFT365 | SOFT30 | SOFT7 | SOFT2 | HARD30 | LAG30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ETH 2020–2021 | 55.271 | 55.506 | 57.591 | 53.173 | 57.730 | 56.721 | 56.155 | 56.031 | 56.362 | 54.124 | 56.362 |
| ETH 2020–2020 | 55.730 | 55.848 | 57.042 | 55.423 | 57.322 | 55.613 | 55.427 | 55.287 | 55.645 | 52.257 | 55.645 |
| ETH 2021–2021 | 54.810 | 55.163 | 58.139 | 50.912 | 58.139 | 57.834 | 56.888 | 56.776 | 57.080 | 56.005 | 57.080 |
| XRP 2020–2021 | 56.684 | 57.538 | 57.716 | 56.506 | 58.096 | 57.615 | 57.196 | 57.226 | 57.029 | 56.533 | 56.998 |
| XRP 2020–2020 | 58.814 | 60.421 | 59.573 | 59.663 | 60.209 | 60.759 | 60.251 | 60.251 | 60.293 | 58.856 | 60.293 |
| XRP 2021–2021 | 54.600 | 54.658 | 55.912 | 53.346 | 55.912 | 54.452 | 54.149 | 54.188 | 53.717 | 54.188 | 53.678 |
| LTC 2020–2021 | 53.245 | 51.533 | 54.710 | 49.690 | 51.740 | 51.527 | 52.221 | 51.977 | 51.986 | 53.421 | 51.490 |
| LTC 2020–2020 | 55.844 | 55.584 | 57.345 | 52.963 | 56.227 | 56.251 | 57.346 | 57.108 | 56.109 | 58.178 | 55.228 |
| LTC 2021–2021 | 50.649 | 47.466 | 52.044 | 46.380 | 47.210 | 46.772 | 47.066 | 46.810 | 47.843 | 48.590 | 47.730 |

ETH SOFT0 57,730 % vs LAST55,271 (borne +0,129 pp), FULL55,506 (+0,154 pp de borne), mais OLD57,591 presque identique et meilleure NLL équilibrée ; en 2021 SOFT0 reproduit OLD, 2020 borne vs LAST négative. XRP SOFT0 58,096 vs OLD57,716, pas de borne positive vs LAST/FULL. LTC meilleurs filtres sous OLD54,710 ; HARD30 53,421. **SOFT30, le bras proche de 60 sur BTC, ne se transporte pas** : ETH56,155, XRP57,196, LTC52,221, sans borne positive vs LAST. Pas de sélection de SOFT0 après résultat. [Agrégats par classe](metrics.json), [code](run.py), pas réserve ni promotion, aucune extrapolation de rentabilité.
