# J+1 · Routeur de régimes cross-fit

[Protocole avant calcul](PROTOCOL.md), 1826 prédictions OOF 2015–19, 731 MONITOR 2020/21. Experts réajustés avant 2020, figés durant MONITOR ; ONLINE actualise le routeur après chaque vraie réponse. Huit états tous suffisamment représentés par classes en OOF. Dix bras de décision (oracle non causal inclus), fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Δ GLOBAL pp | Borne 5% pp | Activations LAST/AGE/AREA/CLOSED |
|---|---:|---:|---:|---:|---:|---:|---|
| LAST | 57.362 % | 56.908 % | 0.000 | 0.000 | 4.971 | 0.750 | 731/0/0/0 |
| AGE | 54.710 % | 56.772 % | -2.651 | -6.478 | 2.319 | -0.006 | 0/731/0/0 |
| AREA | 52.391 % | 53.899 % | -4.971 | -9.469 | 0.000 | 0.000 | 0/0/731/0 |
| CLOSED | 50.121 % | 51.026 % | -7.241 | -12.095 | -2.270 | -5.943 | 0/0/0/731 |
| GLOBAL | 52.391 % | 53.899 % | -4.971 | -9.469 | 0.000 | 0.000 | 0/0/731/0 |
| ROUTER | 52.419 % | 54.036 % | -4.943 | -9.360 | 0.028 | -1.575 | 0/145/503/83 |
| ONLINE | 52.005 % | 53.078 % | -5.357 | -8.423 | -0.386 | -3.220 | 175/116/301/139 |
| LAG | 51.692 % | 53.352 % | -5.669 | -9.860 | -0.699 | -2.096 | 0/141/507/83 |
| PLACEBO | 52.085 % | 53.352 % | -5.277 | -10.059 | -0.306 | -2.480 | 0/215/361/155 |
| ORACLE | 89.548 % | 89.740 % | 32.186 | 28.564 | 37.157 | 34.323 | 416/154/44/42 |

**Conclusion** : ORACLE 89,548 % (656/731 cas couverts, 75 non couverts), non causal, montre de la complémentarité. GLOBAL sélectionné sur OOF donne 52,391 % en MONITOR, ROUTER 52,419 %, LAG 51,692 %, PLACEBO 52,085 %, ONLINE 52,005 %. La meilleure règle MONITOR est LAST 57,362 %, mais elle n'était pas choisie sur OOF et le routeur figé ne l'active jamais. Les états connus ne révèlent pas quand les experts répareraient leurs erreurs, malgré leur couverture collective ; une variation de poids/grammaire à chaque origine n'est pas suffisante. Ne pas re-sélectionner les états sur MONITOR ni confondre oracle et prévision. TWIN 56,317 % non apparié, aucune promotion ni 60 % atteint.

Rejouer : extrait du CSV lignes 1–3654 LF vérifié par FNV1a64 8bc16902c74ab2e0; `node run.cjs extrait.csv > metrics.json`. [Runner](run.cjs), [agrégats](metrics.json), dont changements et réparations. Aucun prix brut, poids/route ajustée ou résultat individuel publié.
