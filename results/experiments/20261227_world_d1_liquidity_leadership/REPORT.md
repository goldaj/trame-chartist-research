# Token monde J+1 · Leadership de volume entre altcoins
27 décembre 2026. **Résultat négatif sur les quatre actifs.** [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/blob/6180c06efc51b66ecad57d0d91b1adf8f4f427e9/results/experiments/20261227_world_d1_liquidity_leadership/PROTOCOL.md), [runner](run.py), [agrégats et SHA-256](metrics.json).

Archives natives BTC/USD, ETH/USD, XRP/USD, LTC/USD Bitstamp (2018–21) préexistantes, seize fichiers annuels, empreintes vérifiées avant fit ; les trois chevauchements d'année LTC sont retirés par année annoncée (cf. trim dans les agrégats). 697 TRAIN, 731 MONITOR, 333 non-hausses et 398 hausses. Aucun historique volume nul exclu après chauffe. Empreinte SHA256 dates:labels cbb35391ae1dad1c3c78c93d871aac0c011aa566b45c77860fc61cf0f668b1b6. Invariance à modification d'alts à t et futur et BTC après t : PASS. Deux sorties JSON identiques octet pour octet, Python/NumPy cloud un fil. Retard d'une journée pour altcoins (pas preuve de première réception). Quatre instruments spot : pas un token financier exhaustif ni une simulation Hyperliquid.

| Bras | BA % | 2020 % | 2021 % | Δ BASE pts | Borne basse pts |
|---|---:|---:|---:|---:|---:|
| BASE | 55.683 | 59.857 | 51.837 | 0,000 | 0,000 |
| BREADTH | 52.995 | 54.959 | 50.845 | -2.687 | -5.622 |
| VOL | 52.695 | 54.959 | 50.287 | -2.988 | -6.076 |
| RET | 52.196 | 52.864 | 51.362 | -3.487 | -6.418 |
| LAG | 52.845 | 54.959 | 50.566 | -2.837 | -5.920 |
| ALL | 51.270 | 52.922 | 49.428 | -4.412 | -7.366 |

Leader volume en MONITOR : ETH 240, XRP 219, LTC 272 ; leader rendement ETH 248, XRP 242, LTC 241 ; leader volume retardé 239/219/273. Le leader volume ne répare aucune des erreurs de BREADTH, dégrade deux décisions ; le leader retardé dégrade une décision. BREADTH lui-même perd 2,687 points par rapport à BTC seul. Combinaison ALL 51,270 % vs BASE 55,683 %. Pas de gain confirmé, ne pas retuner. TWIN 56,317% score gelé non apparié, aucune comparaison de vecteurs. Pas de réserve 2022–26, aucun ordre.

Reproduction : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21` (dossiers des JSON natifs, hashes épinglés dans le runner). Ne publier ni cours bruts ni prévisions par cas ni poids.
