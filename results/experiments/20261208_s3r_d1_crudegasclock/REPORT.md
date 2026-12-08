# D1-604 CRUDEGASCLOCK — stocks de brut et d’essence, deux axes distincts

[Protocole](PROTOCOL.md) gelé avant l’audit (13be75fe4d6daacc9d54de0fb5783b50c7bfaf72). L’[index officiel EIA](https://www.eia.gov/petroleum/supply/weekly/archive/) donne **261 éditions** 2017–21 (52/52/52/53/52), 261 dates observées distinctes. **39, soit 14,9 %, ne sont pas un mercredi** : 34 jeudis, 5 vendredis. Il s’agit de dates de parution, pas d’horodatage de réception. Convention conservative : borne 06 h UTC du jour calendaire suivant, première clôture UTC strictement après, donc J+2 à 00 h UTC pour un rapport daté de J. Le vendredi 22 janvier 2021 couvre le vendredi précédent ; la première origine admissible est le **24 janvier à 00 h UTC** selon cette règle, jamais le mercredi attendu par défaut.

Le téléchargement local de l’index et d’un PDF a expiré (6 s par requête), donc passage au repli préfixé. Les PDF derrière les liens des éditions officielles sont lisibles par la consultation hébergée. **9/261** couples de valeurs vérifiés, pas d’empreinte des octets des PDF. Les quatre combinaisons existent dans cet échantillon choisi par calendrier et fixtures ; aucune fréquence générale déduite.

| Édition | Semaine finissant | Delta brut hors SPR / essence totale, millions de barils | Signes |
|---|---|---:|---|
| [2017-07-06](https://www.eia.gov/petroleum/supply/weekly/archive/2017/2017_07_06/pdf/table4.pdf) | 2017-06-30 | -6.3 / -3.7 | -- |
| [2017-12-13](https://www.eia.gov/petroleum/supply/weekly/archive/2017/2017_12_13/pdf/table4.pdf) | 2017-12-08 | -5.1 / 5.7 | -+ |
| [2018-07-05](https://www.eia.gov/petroleum/supply/weekly/archive/2018/2018_07_05/pdf/table4.pdf) | 2018-06-29 | 1.2 / -1.5 | +- |
| [2019-07-03](https://www.eia.gov/petroleum/supply/weekly/archive/2019/2019_07_03/pdf/table4.pdf) | 2019-06-28 | -1.1 / -1.6 | -- |
| [2020-04-01](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_01/pdf/table4.pdf) | 2020-03-27 | 13.8 / 7.5 | ++ |
| [2020-04-22](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_22/pdf/table4.pdf) | 2020-04-17 | 15 / 1 | ++ |
| [2020-07-01](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_07_01/pdf/table4.pdf) | 2020-06-26 | -7.2 / 1.2 | -+ |
| [2021-01-22](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_01_22/pdf/table4.pdf) | 2021-01-15 | 4.4 / -0.3 | +- |
| [2021-07-08](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_07_08/pdf/table4.pdf) | 2021-07-02 | -6.9 / -6.1 | -- |

**Ne pas soustraire les niveaux arrondis.** Le 5 juillet 2018 donne +1,2 M de brut dans la colonne de variation, et non +1,3 ; les 13 décembre 2017 et 8 juillet 2021 donnent deux autres exemples. **Ne pas substituer une série moderne.** Pour la semaine du 27 mars 2020, édition du 1er avril : 64,7 M barils de propane/propylène, contre 59,134 M dans la [série rétrospective excluant le propylène en terminaux](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WPRSTUS1), environ −8,6 %. Le propane n’est pas un champ du token. Un signe de variation indique un stock, pas une surprise de consensus ou une mesure directe de demande.

[Calendrier](calendar.json) SHA-256 `1af8cab3e5f97f510e51b7cdc2e57900850df1c13420592ec9e4528eedba8df1` ; deux replays Node identiques ; [métriques](metrics.json). Commande : `node research/token_grammar/crudegasclock_d1.mjs results/experiments/20261208_s3r_d1_crudegasclock/calendar.json`. Les autres 252 éditions restent à numériser et valider avant modèle. Pas de BTC, de labels ni de réserve.
