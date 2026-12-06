# Cycle 12 · TIDE-CHECK

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/03c113a83165d1ba2a8ae757d62947b58134efc0/research/s3r_exotic/PROTOCOL_12_TIDECHECK.md). Cinq plis annuels BTC/USD Bitstamp H1 sans recouvrement des cibles évaluées, 20 h d’embargo à chaque frontière. ORBIT-4 et ORBIT-4 + horloge UTC entraînés sur le même passé, modèle gelé pour l’année. C’est une **vérification rétrospective**, pas une validation indépendante, et les chiffres ne s’ajoutent pas ni ne remplacent ceux des 17 520 cas MONITOR d’origine : les années et ajustements diffèrent.

| Année | Heures | ORBIT-4 | + horloge UTC | Écart |
|---|---:|---:|---:|---:|
| 2017 | 8 760 | 53,44 % | 53,63 % | +0,19 pp |
| 2018 | 8 760 | 56,22 % | 56,79 % | +0,57 pp |
| 2019 | 8 760 | 55,42 % | 55,48 % | +0,06 pp |
| 2020 | 8 760 | 55,49 % | 55,86 % | +0,36 pp |
| 2021 | 8 760 | 53,23 % | 53,59 % | +0,36 pp |
| Regroupé, seuil propre à chaque pli | 43 800 | 54,70 % | **55,01 %** | +0,31 pp |

IC 95 % apparié mensuel regroupé **[+0,10 ; +0,51] pp**. Parmi les années, seule 2018 a un intervalle individuel strictement positif. L’horloge seule fait 50,32 % regroupés, Ridge20 fait 54,08 %. Le sens du delta est positif cinq années sur cinq dans ce diagnostic, mais l'horloge avait été repérée sur ces données historiques : l'intervalle est descriptif, sans correction de la recherche. Aucun candidat promu, seuil de 60 % non atteint et aucun jeu réservé ouvert.

Vérifications : chaque pli applique une coupure stricte et un embargo avant ses cibles ; rejeu métriques et fichier de cas identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.tide_check --out exotic12` sous Python 3.12.16 / NumPy 2.3.5. Voir [métriques, empreintes et Brier](metrics.json), données par cas hors Git.

**Suite** : conserver ORBIT + horloge comme repère simple en complément d’ORBIT-4, puis tester une grammaire de temps/volatilité adaptative frugale ou un encodeur à partir de la réaction conditionnelle de cette ancre, sans choisir d'année « gagnante ».
