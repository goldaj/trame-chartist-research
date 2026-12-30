# Grammaire des barycentres temporels de masse signée J+1

**Conclusion : pas de promotion.** L'ordre des centres de masse n'offre pas un gain robuste; la distance entre centres réduit une partie des dommages par rapport à l'ordre, mais reste en dessous de LAST. [Préenregistrement](PREREGISTRATION.md). Réserve 2022–2026 fermée.

## Méthode et contrôles
Sur huit retours ppm signés déjà clôturés, pour chaque signe séparément, les moments sont les sommes de l'indice multiplié par |r|, r², ou 1. Le signe de la différence des barycentres se calcule exactement avec entiers longs : (U B-D A), où A, B sont les masses positive et négative, U, D leurs moments temporels. La distance compare |U B−D A| à A B (un jour) sans division. Zéro de masse a son propre état. Le rapport BAG et CENTRE-JOINT gardent le tiers de masse positive. Rotation, inversion temporelle et retard suivent le protocole. Le signe natif courant accompagne chaque token. Les tables de fréquences lissées sont ajustées sur TRAIN seul; cinq exemples de chaque classe ou retour LAST. CAL ne sert qu'au support dual de l'oracle rétrospectif. Un modèle à support TRAIN seul peut donc dépasser son plafond dual sur une fenêtre; il n'est pas contraint par ce dernier.

12/12 BA LAST/COUNT8 et **6/6 BA BAG, témoin déjà évalué**, parfaitement reproduites. 48 nouveaux scores, 18 replays, 66 au total. 6 561 mots synthétiques, trois pondérations par mot, vérification de l'absence de masse, inversion de signe/ordre, translation du repère temporel (+43), invariance à l'échelle et calcul indépendant exact sur petits entiers; 116 préfixes. Deux exécutions identiques 5.456 et 5.109 s, empreinte FNV JSON 73f52e684b6f15c4. Les chiffres sont des agrégats. Reproduction Node : `node backtest.js <CSV tronqué à 2021>` (empreinte contrôlée).

| Fenêtre | Modèle | BA (%) | b LAST (pp) | b COUNT8 (pp) | R/D | Support dual | Oracle dual (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — | — |
| 2015 | MASS | 44,075 | -0,045 | -17,402 | 1/1 | 363/365 | 55,925 |
| 2015 | ENERGY | 44,075 | -0,045 | -17,402 | 1/1 | 363/365 | 55,925 |
| 2015 | COUNT-CENTRE | 44,075 | -0,045 | -17,402 | 1/1 | 363/365 | 57,074 |
| 2015 | BAG | 51,201 | 3,153 | -8,438 | 62/39 | 365/365 | 57,803 |
| 2015 | CENTRE-JOINT | 52,315 | 3,908 | -8,078 | 74/46 | 346/365 | 56,954 |
| 2015 | MASS-SEPARATION | 43,674 | -3,908 | -18,378 | 25/28 | 363/365 | 56,326 |
| 2015 | MASS-ROT | 44,075 | -0,045 | -17,402 | 1/1 | 363/365 | 55,925 |
| 2015 | MASS-REV | 44,075 | -0,045 | -17,402 | 1/1 | 363/365 | 55,925 |
| 2015 | MASS-LAG7 | 48,545 | -1,878 | -11,418 | 93/77 | 363/365 | 55,958 |
| 2016 | LAST | 46,932 | — | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — | — |
| 2016 | MASS | 49,038 | -0,452 | -10,308 | 62/40 | 363/366 | 54,231 |
| 2016 | ENERGY | 49,771 | -0,463 | -9,681 | 57/34 | 363/366 | 53,663 |
| 2016 | COUNT-CENTRE | 47,573 | 0,000 | -12,491 | 2/0 | 363/366 | 55,366 |
| 2016 | BAG | 48,388 | -4,771 | -10,789 | 77/83 | 366/366 | 53,123 |
| 2016 | CENTRE-JOINT | 49,679 | -2,600 | -9,101 | 74/77 | 352/366 | 55,430 |
| 2016 | MASS-SEPARATION | 47,573 | 0,000 | -12,491 | 2/0 | 363/366 | 52,189 |
| 2016 | MASS-ROT | 47,573 | 0,000 | -12,491 | 2/0 | 363/366 | 55,513 |
| 2016 | MASS-REV | 49,038 | -0,452 | -10,308 | 62/40 | 363/366 | 54,231 |
| 2016 | MASS-LAG7 | 49,789 | -1,461 | -11,291 | 52/58 | 363/366 | 52,381 |
| 2017 | LAST | 53,403 | — | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — | — |
| 2017 | MASS | 52,222 | -4,799 | -2,896 | 92/92 | 363/365 | 53,953 |
| 2017 | ENERGY | 52,405 | -4,695 | -2,365 | 93/95 | 363/365 | 53,584 |
| 2017 | COUNT-CENTRE | 51,298 | -7,404 | -2,788 | 122/133 | 353/365 | 53,480 |
| 2017 | BAG | 52,788 | -4,498 | -2,223 | 80/85 | 365/365 | 54,926 |
| 2017 | CENTRE-JOINT | 52,833 | -3,866 | -2,157 | 69/78 | 351/365 | 56,858 |
| 2017 | MASS-SEPARATION | 53,632 | -4,480 | -0,360 | 132/138 | 363/365 | 54,979 |
| 2017 | MASS-ROT | 50,652 | -7,662 | -3,783 | 101/119 | 363/365 | 53,403 |
| 2017 | MASS-REV | 52,222 | -4,799 | -2,896 | 92/92 | 363/365 | 53,953 |
| 2017 | MASS-LAG7 | 54,339 | -5,449 | -0,664 | 87/89 | 363/365 | 57,748 |
| 2018 | LAST | 55,632 | — | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — | — |
| 2018 | MASS | 53,676 | -7,654 | -2,872 | 59/66 | 365/365 | 56,216 |
| 2018 | ENERGY | 53,340 | -5,920 | -2,196 | 32/39 | 365/365 | 57,085 |
| 2018 | COUNT-CENTRE | 54,430 | -7,088 | -1,832 | 57/61 | 352/365 | 56,711 |
| 2018 | BAG | 51,927 | -8,767 | -3,032 | 59/72 | 321/365 | 55,764 |
| 2018 | CENTRE-JOINT | 52,269 | -7,256 | -2,997 | 53/65 | 284/365 | 56,159 |
| 2018 | MASS-SEPARATION | 54,246 | -4,448 | -0,611 | 43/48 | 365/365 | 55,863 |
| 2018 | MASS-ROT | 51,194 | -10,171 | -5,128 | 62/78 | 365/365 | 55,632 |
| 2018 | MASS-REV | 53,676 | -7,654 | -2,872 | 59/66 | 365/365 | 56,216 |
| 2018 | MASS-LAG7 | 47,078 | -14,249 | -9,474 | 74/105 | 365/365 | 55,632 |
| 2019 | LAST | 48,995 | — | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — | — |
| 2019 | MASS | 52,174 | 0,183 | -3,430 | 65/50 | 364/365 | 53,268 |
| 2019 | ENERGY | 53,400 | -1,428 | -2,319 | 99/82 | 364/365 | 53,118 |
| 2019 | COUNT-CENTRE | 54,646 | -2,151 | 0,217 | 139/118 | 350/365 | 54,512 |
| 2019 | BAG | 53,462 | -0,171 | -1,550 | 79/65 | 365/365 | 56,557 |
| 2019 | CENTRE-JOINT | 53,796 | -0,132 | -1,508 | 94/78 | 358/365 | 58,054 |
| 2019 | MASS-SEPARATION | 51,370 | -3,326 | -3,767 | 133/125 | 364/365 | 51,088 |
| 2019 | MASS-ROT | 52,401 | -1,381 | -2,960 | 124/112 | 364/365 | 58,798 |
| 2019 | MASS-REV | 52,174 | 0,183 | -3,430 | 65/50 | 364/365 | 53,268 |
| 2019 | MASS-LAG7 | 54,392 | 1,570 | -1,434 | 53/36 | 364/365 | 55,397 |
| 2020–21 | LAST | 57,362 | — | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — | — |
| 2020–21 | MASS | 50,421 | -10,193 | -6,045 | 96/145 | 727/731 | 57,362 |
| 2020–21 | ENERGY | 50,676 | -10,375 | -5,738 | 114/160 | 727/731 | 57,362 |
| 2020–21 | COUNT-CENTRE | 51,230 | -9,293 | -5,130 | 90/131 | 727/731 | 57,362 |
| 2020–21 | BAG | 51,368 | -10,617 | -4,483 | 150/194 | 731/731 | 57,362 |
| 2020–21 | CENTRE-JOINT | 53,997 | -7,293 | -2,268 | 120/138 | 696/731 | 58,250 |
| 2020–21 | MASS-SEPARATION | 55,692 | -5,209 | -0,473 | 114/123 | 727/731 | 57,362 |
| 2020–21 | MASS-ROT | 52,278 | -8,546 | -4,608 | 114/149 | 727/731 | 57,362 |
| 2020–21 | MASS-REV | 50,421 | -10,193 | -6,045 | 96/145 | 727/731 | 57,362 |
| 2020–21 | MASS-LAG7 | 54,557 | -5,735 | -1,614 | 96/99 | 727/731 | 57,362 |

## Interprétation

- **Inversion temporelle = renommage bijectif des codes** : pour les deux masses non nulles, ordre 0 ↔ 2, état 1 et 3 conservés. Le signe natif n'est pas inversé. Le fit par fréquences et ses seuils de soutien sont équivariants. MASS-REV diffère numériquement de MASS sur 363/363/363/365/364/727 événements, pourtant zéro décision différente sur les six fenêtres. Ne pas traiter cette inversion comme un témoin indépendant; elle certifie une symétrie du modèle. Rotation et retard ne sont pas ce renommage.
- 2019 MASS 52,174 contre LAST 48,995, b +0,183 pp, mais b −3,430 contre COUNT8, BAG 53,462 et retard 54,392 (b +1,570 LAST). CENTRE-JOINT 53,796, b −0,132 LAST. Pas d'avantage robuste du centre pondéré par amplitude.
- 2020–21 MASS 50,421 %, 96 R/145 D, b −10,193 LAST 57,362. ENERGY 50,676, COUNT-CENTRE 51,230. MASS-SEPARATION 55,692 % améliore MASS (b +1,701 pp), mais 114R/123D contre LAST (44R/66D classe 0,70R/57D classe 1), b −5,209 LAST et −0,473 COUNT8 ; plafond dual exact LAST malgré 727/731 origines soutenues. Joint masse-centre 53,997 (120R138D, support696), plafond58,250 ; les centres ne donnent pas un plafond utile ≥60.
- 5/54 scores de variantes ont une borne positive LAST (dont BAG rejoué et REV/retard), 0/54 positives LAST et COUNT8 ensemble, 0/54 atteignent 60 %. Aucun des plafonds ne franchit 60 : maximum libre 59,080 et dual 58,798 (ROT, 2019). Le meilleur score causal nouveau, 55,692, est encore sous la référence récente. Aucun choix selon le test.

**Décision :** conserver la famille comme résultat négatif et distinguer l'alias de la véritable perturbation. Aucun réglage de seuil sur ces fenêtres.
