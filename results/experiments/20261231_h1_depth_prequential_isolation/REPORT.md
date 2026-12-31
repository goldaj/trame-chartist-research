# H+1 — retour d'une réponse sur la profondeur historique des prix

**Non promu.** Le test porte sur les règles de profondeur les plus intéressantes du [parent](../20261231_h1_price_depth/REPORT.md), comparées aux contrôles lag et à LAST/COUNT8. [Protocole](PROTOCOL.md) défini avant calcul.

## Contrôle
16 SHA horaires Bitstamp, TRAIN4215, CAL4416, deux fenêtres DEV2019 de1335 indépendantes. 16/16 BA statiques exactes (LAST/COUNT du parent terminal, six profondeurs du parent price depth). 1 024 géométries, distinctions456/691/609, 364 préfixes des features et égalités de sous-ensemble parent, 16 préfixes des décisions, quatre tests d'initialisation et quatre inversions de première réponse pour tous les huit experts. 2,974 et2,859 s, deux sorties identiques, SHA256 local `82280a10f3d281cf40781d47c558c9ef4b05e18c6cf62d05343b8155c535fedf`. ROLL720 désigne les 720 dernières réponses connues, pas les heures continues à travers les lacunes entre CAL et DEV. Aucune réserve ni publication de prix/décisions individuelles.

| DEV 2019 | Modèle | TRAIN BA% | Gel même état BA% | Online BA% | Borne feedback pp | R/D feedback | Borne vs LAST online pp | Borne vs COUNT online pp | Borne vs lag online pp |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| août–sept. | LAST EXPAND | 54,954 | 54,954 | 54,954 | 0,000 | 0/0 | 0,000 | -0,712 | — |
| août–sept. | LAST ROLL720 | 54,954 | 54,954 | 54,954 | 0,000 | 0/0 | 0,000 | 1,143 | — |
| août–sept. | COUNT8 EXPAND | 55,268 | 55,340 | 55,340 | 0,000 | 0/0 | 0,146 | 0,000 | — |
| août–sept. | COUNT8 ROLL720 | 55,268 | 53,058 | 51,936 | -3,566 | 200/225 | -5,135 | 0,000 | — |
| août–sept. | DEPTH-RANGE EXPAND | 55,326 | 55,326 | 55,326 | 0,000 | 0/0 | -0,065 | -0,566 | -0,065 |
| août–sept. | DEPTH-RANGE ROLL720 | 55,326 | 54,708 | 53,780 | -2,208 | 53/63 | -2,983 | -0,359 | -1,062 |
| août–sept. | LAG-DEPTH-RANGE EXPAND | 54,954 | 54,954 | 54,954 | 0,000 | 0/0 | 0,000 | -0,712 | -0,868 |
| août–sept. | LAG-DEPTH-RANGE ROLL720 | 54,954 | 55,071 | 53,096 | -3,435 | 59/87 | -3,439 | -0,474 | -2,548 |
| août–sept. | DEPTH-BODY EXPAND | 54,954 | 54,889 | 54,954 | -0,151 | 2/1 | -0,301 | -0,840 | -0,301 |
| août–sept. | DEPTH-BODY ROLL720 | 54,954 | 54,954 | 54,289 | -2,354 | 92/100 | -2,354 | 0,204 | -1,343 |
| août–sept. | LAG-DEPTH-BODY EXPAND | 54,954 | 54,954 | 54,954 | 0,000 | 0/0 | 0,000 | -0,712 | -0,372 |
| août–sept. | LAG-DEPTH-BODY ROLL720 | 54,954 | 54,395 | 53,324 | -2,405 | 90/113 | -3,143 | -0,774 | -3,353 |
| août–sept. | DEPTH-TAIL-ONLY EXPAND | 55,097 | 55,097 | 55,097 | 0,000 | 0/0 | -0,252 | -0,749 | -0,237 |
| août–sept. | DEPTH-TAIL-ONLY ROLL720 | 55,097 | 53,788 | 52,872 | -2,970 | 123/148 | -3,548 | -1,084 | -3,995 |
| août–sept. | LAG-DEPTH-TAIL-ONLY EXPAND | 54,954 | 54,954 | 54,882 | -0,214 | 0/1 | -0,214 | -0,827 | -0,674 |
| août–sept. | LAG-DEPTH-TAIL-ONLY ROLL720 | 54,954 | 54,954 | 55,229 | -0,622 | 61/52 | -0,622 | 1,262 | 0,958 |
| nov.–déc. | LAST EXPAND | 57,019 | 57,019 | 57,019 | 0,000 | 0/0 | 0,000 | -0,093 | — |
| nov.–déc. | LAST ROLL720 | 57,019 | 57,019 | 57,019 | 0,000 | 0/0 | 0,000 | -1,278 | — |
| nov.–déc. | COUNT8 EXPAND | 57,022 | 56,870 | 56,946 | 0,000 | 1/0 | -0,300 | 0,000 | — |
| nov.–déc. | COUNT8 ROLL720 | 57,022 | 55,679 | 56,707 | -1,284 | 213/203 | -1,953 | 0,000 | — |
| nov.–déc. | DEPTH-RANGE EXPAND | 57,288 | 57,288 | 57,377 | -0,277 | 6/5 | -0,336 | -0,283 | -0,336 |
| nov.–déc. | DEPTH-RANGE ROLL720 | 57,288 | 55,752 | 56,616 | -0,527 | 58/45 | -1,370 | -1,946 | -0,528 |
| nov.–déc. | LAG-DEPTH-RANGE EXPAND | 57,019 | 57,019 | 57,019 | 0,000 | 0/0 | 0,000 | -0,093 | -1,199 |
| nov.–déc. | LAG-DEPTH-RANGE ROLL720 | 57,019 | 56,461 | 55,857 | -2,016 | 63/73 | -2,318 | -2,828 | -2,015 |
| nov.–déc. | DEPTH-BODY EXPAND | 57,019 | 56,877 | 56,948 | -0,149 | 2/1 | -0,363 | -0,361 | -0,363 |
| nov.–déc. | DEPTH-BODY ROLL720 | 57,019 | 57,019 | 56,221 | -1,778 | 33/45 | -1,778 | -2,336 | -2,095 |
| nov.–déc. | LAG-DEPTH-BODY EXPAND | 57,019 | 57,019 | 57,019 | 0,000 | 0/0 | 0,000 | -0,093 | -0,225 |
| nov.–déc. | LAG-DEPTH-BODY ROLL720 | 57,019 | 55,202 | 56,893 | 0,522 | 75/54 | -1,468 | -1,820 | -0,899 |
| nov.–déc. | DEPTH-TAIL-ONLY EXPAND | 57,017 | 57,017 | 57,027 | -0,295 | 4/4 | -0,598 | -0,527 | -0,598 |
| nov.–déc. | DEPTH-TAIL-ONLY ROLL720 | 57,017 | 56,086 | 55,769 | -1,824 | 99/106 | -2,095 | -2,573 | -3,287 |
| nov.–déc. | LAG-DEPTH-TAIL-ONLY EXPAND | 57,019 | 57,019 | 57,019 | 0,000 | 0/0 | 0,000 | -0,093 | -0,689 |
| nov.–déc. | LAG-DEPTH-TAIL-ONLY ROLL720 | 57,019 | 57,019 | 57,639 | -0,393 | 36/28 | -0,393 | -0,923 | 0,520 |

## Conclusion
- 1/32 bornes feedback positives, exclusivement le **contrôle lag BODY** novembre–décembre sous ROLL720 : 55,202→56,893 %, +1,691 pp,75R54D,b+0,522 contre gel ; −1,468 vs LAST online. Zéro des 12 feedback des trois règles réelles positifs, 10 gains ponctuels sur 32,12 comparaisons aux décisions identiques aux gels ; aucun conjoint ni score≥60.
- **DEPTH-RANGE EXPAND récent 57,288→57,288→57,377 %** ; réparation6/dégradation5, toutes les réparations classe1 et dégradations classe0, borne −0,277 contre même gel. LAST57,019, COUNT online56,946,b−0,336/−0,283. Août–septembre 55,326 % inchangé. Meilleure BA en ligne du panel est le contrôle LAG-DEPTH-TAIL-ONLY ROLL720 récent57,639 %, borne négative feedback, pas supérieure aux deux témoins.
- ROLL720 candidat réel récent 55,752→56,616,58R45D, borne −0,527 contre gel et −1,370 LAST. Un repli dû au petit état initial puis sa remontée n'est pas une amélioration robuste. Ne pas retuner les fenêtres sur ces données déjà explorées. Les bornes sont descriptives, appariées, 1000 blocs24h, pas une preuve d'avantage sur le CUT gelé.

**80 évaluations/rejeux (16 parent,32 gels nouveaux,32 politiques online), zéro nouvel alphabet.**
