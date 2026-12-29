# Excursions ordonnées des clôtures · J+1

Préenregistrement d33bb6ddf1510229a6e33a9a9ac588a7c606723a ; source et créneaux dans [PROTOCOL.md](PROTOCOL.md). Rejouer `node run.js <CSV figé limité aux lignes 1–3654>` avec Node ou le moteur JS du Dot. Deux exécutions identiques (3,52 s et 3,67 s), 19 683 fixtures du calcul par extrema courants et brute force, 116 vérifications de préfixe. 12/12 BA LAST/COUNT8 identiques au [parent](../20261229_d1_mixed_body_range_consensus/REPORT.md). Les six fenêtres restent exploratoires ; réserve fermée.

| Année test | LAST | COUNT8 | NET | E | E+NET | AGE | E-LAG7 | E-REVERSE | E-ROT | E-ABS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 48,693 | 49,823 | 49,557 | 44,059 | 50,122 | 49,823 | 49,141 | 48,059 |
| 2016 | 46,932 | 54,954 | 48,132 | 47,601 | 48,535 | 48,526 | 48,727 | 47,601 | 50,934 | 49,579 |
| 2017 | 53,403 | 49,180 | 51,205 | 49,072 | 48,169 | 50,873 | 53,712 | 49,072 | 54,541 | 52,910 |
| 2018 | 55,632 | 51,347 | 53,106 | 52,484 | 52,431 | 50,428 | 43,341 | 52,484 | 46,529 | 51,337 |
| 2019 | 48,995 | 50,239 | 48,164 | 51,285 | 50,739 | 52,855 | 53,648 | 51,285 | 48,230 | 56,039 |
| 2020–21 | 57,362 | 52,992 | 53,200 | 54,346 | 52,860 | 49,869 | 48,445 | 54,346 | 47,862 | 49,368 |

### Le test dissocie ordre et direction
- E-REVERSE reproduit exactement E sur les six fenêtres, conformément à l'inversion bijective de l'alphabet. Ce n'est pas un témoin indépendant.
- 65/731 états E distincts de NET sur 2020–21, 517 distincts d'E-ROT, 343 d'E-LAG7. 9 vecteurs de décisions distincts sur 10 bras ; AGE est très asymétrique (113 fins anciennes, 618 récentes, aucune égalité). Distinguer une information morphologique de sa capacité prédictive.
- E 2015 : 49,823 % vs LAST 44,059 %, mais COUNT8 55,274 %. E 2020–21 : 54,346 % vs LAST 57,362 %, 123 réparations et 123 dégradations (différence de BA liée aux classes), borne −5,898 pp. Le témoin roté est plus faible, mais cela ne suffit pas à valider E.
- E-ABS 2019 : 56,039 % vs LAST 48,995 %, 97 R/73 D, borne +1,145 pp ; vs COUNT +1,776 et NET +2,419, mais vs E-LAG7 −2,413. 2020–21 49,368 %, 151 R/216 D, borne −12,161 pp vs LAST.
- 0 candidat avec borne strictement positive contre les cinq témoins, aucun transport, aucun objectif 60 % confirmé. Ne pas retuner taille de fenêtre, seuil de dominance ni âge. Les résultats 57,362 % sont ceux du témoin local, pas TWIN par origine.

Sortie [metrics.json](metrics.json) agrégée uniquement : supports, comparaisons appariées, réparations, dégradations, quantiles par blocs. Aucun prix, poids ou résultat individuel publié. Aucun accès aux années 2022–26, aucun trade ni calcul de rentabilité.
