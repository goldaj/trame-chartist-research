# Nombre minimal de points intersectant les intervalles — J+1

**Verdict : négatif, non promu.** Le nombre de points nécessaires pour toucher les corps et extrêmes et le coût marginal de la dernière bougie apportent une partition différente, mais son plafond de décision fixe sous support ne franchit pas 60 % dans ces fenêtres.

[Protocole préalable](PROTOCOL.md), `60788dd1e78ed965288c96a8fffa02921a2478b6`. Six fenêtres BTC D1 Bitstamp, FNV des seules lignes 1–3654 : 8bc16902c74ab2e0. À chaque date close, huit intervalles ; glouton par extrémité droite, contact des bords considéré intersection. Preuve classique : le plus petit endpoint droit se choisit sans augmenter le nombre optimal (remplacer le premier point qui couvre cet intervalle par cet endpoint conserve les intervalles restants qu'il couvrait). Répéter ; alternativement les intervalles sélectionnés sont strictement disjoints et donnent une borne inférieure égale au nombre de points. Vérification exhaustive sur 1296 quadruplets de petits intervalles par fenêtre, incluant points dégénérés et contacts, invariance affine croissante, indépendance de réétiquetage temporel du compte et échange des deux marges par inversion. Marginal ajout 0 ou 1. Le compte est tronqué à 4 ; ASYM compare les marges récente/ancienne, JOINT associe nombre et marge récente. CAL ≥5 par classe, repli LAST ajusté. Pas de trajet intrajournalier supposé, aucune réserve 2022–26.

552/552 BA parent reproduites, 66 nouveaux scores/témoins, 618 évaluations/rejeux. 924 préfixes décisionnels neufs ; deux replays JSON identiques 34,509 et33,462 s, FNV du résultat complet `22ee7adf74a674a0`. Mêmes comparaisons/bootstraps appariés du parent. Métriques publiées pour nouveaux bras et BA parentes uniquement.

## Résultat

- **2020–21 STAB-JOINT corps** : 49,965 %, 139R193D face à LAST 57,362 %, borne −11,608 points LAST/−6,095 COUNT8. Support 683/731, 14 cellules, 628 codes différents du range. Plafond libre 57,613 %, restreint 57,362 % ; 727/731 origines mélangées.
- STAB-RANGE-N 55,925 % (69R74D, b−4,270 LAST, +0,150 COUNT8), 725/731, plafond restreint 58,943 %. RANGE-JOINT 52,285 % (146R195D), même plafond restreint malgré 13 cellules contre 8. Sur ce lot, JOINT-OLD 56,069 %, LAG7 56,261 % ; tous sous LAST, donc la dernière bougie n'offre pas d'avantage temporel isolé.
- Maximum candidat 56,978 % STAB-RANGE-JOINT en 2016, b+2,206 LAST mais −4,000 COUNT8, 326/366 support. Même bras 51,107 % en 2019, 52,285 % en 2020–21 ; aucune robustesse transportée. 9/66 bornes LAST positives (dont témoins), 0/66 LAST+COUNT8, 0/66 ≥60 %. Maximum des plafonds libres 59,469 %, sous support 58,943 % : on ne peut pas obtenir 60 % en choisissant une décision fixe par cellule dans cette famille sur ces fenêtres, même avec les réponses. Cela n'exclut pas les stratégies structurées à état variable ou une autre information.

Ne pas retuner les bornes ou la troncature. Le diagnostic met en évidence la collision des classes malgré l'augmentation de support ; chercher un nouvel état réellement informatif, non un autre réagencement de la même partition.

| Fenêtre | Bras | Support | Cellules | BA (%) | Plafond libre (%) | Plafond support (%) | R/D LAST | b LAST | b COUNT8 |
|---|---|---|---:|---:|---:|---:|---|---:|---:|
| 2015 | STAB-N | 364/365 | 7 | 48,978 | 56,721 | 56,721 | 86/68 | -0,011 | -12,344 |
| 2015 | STAB-MARG | 365/365 | 4 | 54,246 | 55,941 | 55,941 | 141/104 | 1,908 | -5,735 |
| 2015 | STAB-JOINT | 361/365 | 13 | 49,878 | 57,454 | 56,623 | 74/51 | 1,382 | -10,460 |
| 2015 | STAB-ASYM | 365/365 | 6 | 47,133 | 56,006 | 56,006 | 47/36 | -1,551 | -13,652 |
| 2015 | STAB-RANGE-N | 364/365 | 7 | 48,984 | 57,022 | 56,756 | 100/78 | 0,917 | -10,616 |
| 2015 | STAB-RANGE-MARG | 365/365 | 4 | 50,900 | 55,941 | 55,941 | 100/79 | 1,627 | -9,067 |
| 2015 | STAB-RANGE-JOINT | 331/365 | 11 | 47,653 | 57,022 | 55,112 | 104/88 | -0,946 | -13,083 |
| 2015 | STAB-RANGE-ASYM | 365/365 | 6 | 50,020 | 55,941 | 55,941 | 109/91 | 0,493 | -10,128 |
| 2015 | STAB-JOINT-OLD | 361/365 | 13 | 50,858 | 58,799 | 58,799 | 99/73 | 0,683 | -9,523 |
| 2015 | STAB-JOINT-LAG7 | 361/365 | 13 | 49,908 | 58,883 | 58,601 | 108/87 | -0,614 | -12,183 |
| 2015 | STAB-JOINT-SHIFT | 361/365 | 13 | 48,697 | 57,454 | 56,623 | 91/73 | 0,599 | -12,620 |
| 2016 | STAB-N | 366/366 | 6 | 53,727 | 54,789 | 54,789 | 182/168 | -0,723 | -7,044 |
| 2016 | STAB-MARG | 366/366 | 4 | 53,068 | 55,211 | 55,211 | 190/176 | -0,944 | -7,239 |
| 2016 | STAB-JOINT | 365/366 | 11 | 54,231 | 57,179 | 56,941 | 165/143 | 0,443 | -5,723 |
| 2016 | STAB-ASYM | 366/366 | 6 | 52,161 | 54,121 | 54,121 | 166/161 | -1,010 | -8,517 |
| 2016 | STAB-RANGE-N | 360/366 | 8 | 53,462 | 55,714 | 54,991 | 173/157 | -1,098 | -7,410 |
| 2016 | STAB-RANGE-MARG | 366/366 | 4 | 53,068 | 56,126 | 56,126 | 190/176 | -0,944 | -7,239 |
| 2016 | STAB-RANGE-JOINT | 326/366 | 13 | 56,978 | 59,469 | 58,507 | 162/134 | 2,206 | -4,000 |
| 2016 | STAB-RANGE-ASYM | 366/366 | 6 | 53,068 | 55,888 | 55,888 | 190/176 | -0,944 | -7,239 |
| 2016 | STAB-JOINT-OLD | 350/366 | 11 | 50,614 | 56,566 | 56,026 | 131/128 | -1,330 | -10,010 |
| 2016 | STAB-JOINT-LAG7 | 365/366 | 11 | 51,648 | 56,218 | 55,980 | 130/114 | -1,938 | -8,593 |
| 2016 | STAB-JOINT-SHIFT | 365/366 | 11 | 50,421 | 57,179 | 56,941 | 84/78 | -1,985 | -10,362 |
| 2017 | STAB-N | 365/365 | 6 | 50,503 | 53,403 | 53,403 | 112/112 | -7,268 | -3,210 |
| 2017 | STAB-MARG | 365/365 | 4 | 45,446 | 54,554 | 54,554 | 101/136 | -12,878 | -8,230 |
| 2017 | STAB-JOINT | 365/365 | 10 | 50,641 | 56,101 | 56,101 | 99/97 | -7,020 | -3,196 |
| 2017 | STAB-ASYM | 365/365 | 6 | 43,696 | 58,102 | 58,102 | 137/174 | -14,751 | -10,025 |
| 2017 | STAB-RANGE-N | 358/365 | 8 | 48,828 | 56,968 | 55,848 | 125/136 | -10,085 | -5,879 |
| 2017 | STAB-RANGE-MARG | 365/365 | 4 | 46,749 | 53,403 | 53,403 | 150/191 | -12,882 | -7,078 |
| 2017 | STAB-RANGE-JOINT | 334/365 | 13 | 50,025 | 57,822 | 56,685 | 110/120 | -9,640 | -4,612 |
| 2017 | STAB-RANGE-ASYM | 365/365 | 6 | 50,039 | 53,403 | 53,403 | 133/149 | -9,133 | -4,560 |
| 2017 | STAB-JOINT-OLD | 365/365 | 10 | 50,191 | 56,596 | 56,596 | 111/131 | -7,505 | -3,885 |
| 2017 | STAB-JOINT-LAG7 | 358/365 | 10 | 52,172 | 55,044 | 55,044 | 116/133 | -6,329 | -2,442 |
| 2017 | STAB-JOINT-SHIFT | 365/365 | 10 | 50,839 | 56,101 | 56,101 | 34/40 | -5,920 | -3,930 |
| 2018 | STAB-N | 317/365 | 6 | 43,262 | 58,230 | 55,632 | 136/181 | -18,903 | -13,635 |
| 2018 | STAB-MARG | 365/365 | 4 | 52,538 | 56,262 | 56,262 | 122/133 | -8,436 | -4,032 |
| 2018 | STAB-JOINT | 306/365 | 12 | 46,915 | 58,266 | 55,668 | 89/119 | -13,218 | -8,800 |
| 2018 | STAB-ASYM | 365/365 | 6 | 48,991 | 55,899 | 55,899 | 131/155 | -11,280 | -6,408 |
| 2018 | STAB-RANGE-N | 334/365 | 6 | 44,352 | 58,104 | 55,632 | 121/163 | -17,943 | -12,821 |
| 2018 | STAB-RANGE-MARG | 365/365 | 4 | 44,368 | 55,632 | 55,632 | 162/203 | -17,693 | -11,998 |
| 2018 | STAB-RANGE-JOINT | 307/365 | 10 | 47,669 | 58,104 | 55,632 | 60/87 | -12,569 | -7,505 |
| 2018 | STAB-RANGE-ASYM | 365/365 | 6 | 44,368 | 55,632 | 55,632 | 162/203 | -17,693 | -11,998 |
| 2018 | STAB-JOINT-OLD | 300/365 | 12 | 44,379 | 59,231 | 55,632 | 80/121 | -16,462 | -12,485 |
| 2018 | STAB-JOINT-LAG7 | 322/365 | 12 | 48,295 | 56,602 | 56,322 | 132/158 | -12,399 | -6,914 |
| 2018 | STAB-JOINT-SHIFT | 306/365 | 12 | 48,907 | 58,266 | 55,668 | 78/102 | -11,233 | -7,440 |
| 2019 | STAB-N | 364/365 | 7 | 49,743 | 53,632 | 53,632 | 174/171 | -7,140 | -4,152 |
| 2019 | STAB-MARG | 365/365 | 4 | 48,086 | 53,363 | 53,363 | 122/122 | -6,060 | -5,542 |
| 2019 | STAB-JOINT | 357/365 | 12 | 48,383 | 55,627 | 55,345 | 140/140 | -6,441 | -5,382 |
| 2019 | STAB-ASYM | 365/365 | 6 | 50,362 | 53,759 | 53,759 | 131/123 | -4,494 | -2,977 |
| 2019 | STAB-RANGE-N | 356/365 | 8 | 50,391 | 52,669 | 52,403 | 157/152 | -6,852 | -4,376 |
| 2019 | STAB-RANGE-MARG | 365/365 | 4 | 51,005 | 52,545 | 52,545 | 186/179 | -7,022 | -3,554 |
| 2019 | STAB-RANGE-JOINT | 310/365 | 13 | 51,107 | 53,794 | 53,512 | 136/127 | -4,465 | -3,256 |
| 2019 | STAB-RANGE-ASYM | 365/365 | 6 | 51,005 | 52,762 | 52,762 | 186/179 | -7,022 | -3,554 |
| 2019 | STAB-JOINT-OLD | 363/365 | 12 | 51,189 | 55,493 | 55,227 | 172/164 | -5,866 | -2,933 |
| 2019 | STAB-JOINT-LAG7 | 350/365 | 12 | 47,763 | 55,895 | 55,179 | 148/154 | -8,254 | -5,950 |
| 2019 | STAB-JOINT-SHIFT | 345/365 | 12 | 47,881 | 55,627 | 54,397 | 59/63 | -4,936 | -8,346 |
| 2020–2021 | STAB-N | 728/731 | 8 | 48,601 | 57,613 | 57,362 | 150/217 | -12,834 | -7,245 |
| 2020–2021 | STAB-MARG | 731/731 | 4 | 49,739 | 57,362 | 57,362 | 159/223 | -12,563 | -6,724 |
| 2020–2021 | STAB-JOINT | 683/731 | 14 | 49,965 | 57,613 | 57,362 | 139/193 | -11,608 | -6,095 |
| 2020–2021 | STAB-ASYM | 731/731 | 6 | 48,912 | 57,362 | 57,362 | 147/225 | -12,565 | -7,057 |
| 2020–2021 | STAB-RANGE-N | 725/731 | 8 | 55,925 | 59,044 | 58,943 | 69/74 | -4,270 | 0,150 |
| 2020–2021 | STAB-RANGE-MARG | 731/731 | 4 | 49,482 | 57,362 | 57,362 | 144/220 | -11,452 | -6,554 |
| 2020–2021 | STAB-RANGE-JOINT | 652/731 | 13 | 52,285 | 59,069 | 58,943 | 146/195 | -8,741 | -3,541 |
| 2020–2021 | STAB-RANGE-ASYM | 731/731 | 6 | 49,463 | 57,876 | 57,876 | 171/245 | -11,642 | -6,598 |
| 2020–2021 | STAB-JOINT-OLD | 683/731 | 14 | 56,069 | 57,613 | 57,362 | 60/66 | -3,940 | -0,154 |
| 2020–2021 | STAB-JOINT-LAG7 | 723/731 | 14 | 56,261 | 58,514 | 58,413 | 100/99 | -3,431 | 0,262 |
| 2020–2021 | STAB-JOINT-SHIFT | 683/731 | 14 | 45,806 | 57,613 | 57,362 | 214/289 | -16,401 | -10,740 |

[Métriques agrégées](metrics.json) · [Code](run.js). `node run.js <CSV historique limité aux lignes 1–3654>` ; empreinte contrôlée, aucun prix ou vecteur individuel publié.
