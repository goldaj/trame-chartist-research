# Rang de longueur minimale OHLC — J+1

Protocole [gelé](PROTOCOL.md) au commit 87963e24cc50cb5146e24efb3add6a276829d981, 30 décembre 2026. **Résultat négatif : aucun des 60 nouveaux scores n'atteint 60 %, aucun bras n'a une borne de différence positive contre LAST et COUNT8 ensemble.** 

## Contrôles
3653 jours 2012–21, fichier source et hash vérifiés par le script, sans réserve. 505 fixtures, dont 70 distinctions de rang MIN/RANGE dans le sous-test apparié; 116 préfixes; 12/12 BA témoins parent reproduites exactement, deux exécutions identiques (6,514 s et 6.641 s), FNV64 du JSON compact 176f01427b277d71. Exécuter `node run.js <copie bornée du CSV>`; résultats agrégés dans [results.json](results.json). 

MIN=2(H-L)-|C-O| et MAX=2(H-L)+|C-O| sont les longueurs des deux parcours minimaux alternatifs, pas une reconstruction du mouvement réel ni une mesure de microstructure. Pour un parcours continu compatible avec OHLC, MIN est une borne inférieure; MAX n'est pas une borne supérieure sur la trajectoire réelle, qui peut osciller davantage. Le ratio MAX/MIN est la transformation monotone (2+x)/(2-x) de x=|C-O|/(H-L), convention rang compatible à range nul. AMB4/RATIO4 reproduisent les mêmes statistiques dans les six fenêtres, donc pas deux preuves indépendantes.

## Scores appariés (en %, bornes des différences en points)
| Fenêtre | Bras | BA | Borne absolue | b vs LAST | b vs COUNT8 | Plafond dual | Appui dual |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — | — |
| 2015 | MIN4 | 48,246 | 44,857 | -0,212 | -11,838 | 56,076 | 365 |
| 2015 | MAX4 | 48,045 | 43,999 | 0,045 | -13,101 | 57,922 | 365 |
| 2015 | RANGE4 | 49,743 | 44,347 | 1,750 | -12,734 | 59,366 | 365 |
| 2015 | BODY4 | 48,463 | 43,506 | 0,432 | -13,281 | 56,440 | 365 |
| 2015 | AMB4 | 47,432 | 44,373 | -0,466 | -13,512 | 58,282 | 365 |
| 2015 | MIN-ABS | 48,625 | 45,685 | 1,044 | -11,962 | 56,608 | 365 |
| 2015 | MIN-LAG1 | 49,444 | 44,880 | 2,342 | -12,494 | 55,941 | 365 |
| 2015 | MIN-LAG7 | 49,724 | 46,338 | 1,953 | -10,768 | 56,506 | 365 |
| 2015 | MIN-ROT | 45,836 | 42,280 | -1,181 | -15,235 | 56,874 | 365 |
| 2015 | RATIO4 | 47,432 | 44,373 | -0,466 | -13,512 | 58,282 | 365 |
| 2016 | LAST | 46,932 | — | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — | — |
| 2016 | MIN4 | 46,300 | 42,701 | -3,609 | -12,906 | 56,566 | 366 |
| 2016 | MAX4 | 45,971 | 41,873 | -6,419 | -12,807 | 57,601 | 366 |
| 2016 | RANGE4 | 43,187 | 39,470 | -7,584 | -15,898 | 57,683 | 366 |
| 2016 | BODY4 | 43,040 | 38,583 | -8,432 | -16,170 | 57,363 | 366 |
| 2016 | AMB4 | 43,086 | 39,950 | -6,244 | -17,069 | 56,914 | 366 |
| 2016 | MIN-ABS | 45,742 | 42,215 | -4,089 | -13,379 | 57,170 | 366 |
| 2016 | MIN-LAG1 | 47,363 | 42,326 | -5,476 | -12,647 | 56,081 | 366 |
| 2016 | MIN-LAG7 | 47,408 | 43,810 | -3,866 | -11,309 | 56,575 | 366 |
| 2016 | MIN-ROT | 47,436 | 44,116 | -3,694 | -10,915 | 56,484 | 366 |
| 2016 | RATIO4 | 43,086 | 39,950 | -6,244 | -17,069 | 56,914 | 366 |
| 2017 | LAST | 53,403 | — | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — | — |
| 2017 | MIN4 | 49,088 | 45,043 | -9,911 | -6,825 | 56,568 | 365 |
| 2017 | MAX4 | 50,654 | 46,377 | -8,898 | -3,285 | 54,923 | 365 |
| 2017 | RANGE4 | 48,502 | 44,599 | -9,799 | -5,915 | 54,585 | 365 |
| 2017 | BODY4 | 50,808 | 47,414 | -6,788 | -3,152 | 55,323 | 365 |
| 2017 | AMB4 | 54,769 | 50,217 | -3,935 | -0,317 | 55,446 | 365 |
| 2017 | MIN-ABS | 48,653 | 44,587 | -8,973 | -5,480 | 55,572 | 365 |
| 2017 | MIN-LAG1 | 50,437 | 47,105 | -6,824 | -3,621 | 54,632 | 365 |
| 2017 | MIN-LAG7 | 53,601 | 49,211 | -4,226 | 0,229 | 55,384 | 365 |
| 2017 | MIN-ROT | 49,991 | 46,806 | -6,914 | -4,686 | 54,065 | 365 |
| 2017 | RATIO4 | 54,769 | 50,217 | -3,935 | -0,317 | 55,446 | 365 |
| 2018 | LAST | 55,632 | — | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — | — |
| 2018 | MIN4 | 51,768 | 47,766 | -8,296 | -4,090 | 56,075 | 365 |
| 2018 | MAX4 | 52,263 | 48,463 | -6,769 | -3,522 | 55,800 | 365 |
| 2018 | RANGE4 | 54,672 | 51,297 | -4,882 | -0,728 | 56,913 | 365 |
| 2018 | BODY4 | 49,602 | 45,603 | -10,969 | -6,387 | 56,938 | 365 |
| 2018 | AMB4 | 49,075 | 46,413 | -10,135 | -6,484 | 55,632 | 365 |
| 2018 | MIN-ABS | 53,359 | 49,383 | -7,045 | -2,302 | 56,090 | 365 |
| 2018 | MIN-LAG1 | 53,107 | 49,581 | -8,180 | -2,834 | 56,717 | 365 |
| 2018 | MIN-LAG7 | 51,515 | 48,226 | -8,506 | -4,877 | 59,685 | 365 |
| 2018 | MIN-ROT | 52,622 | 48,872 | -7,152 | -2,980 | 56,675 | 365 |
| 2018 | RATIO4 | 49,075 | 46,413 | -10,135 | -6,484 | 55,632 | 365 |
| 2019 | LAST | 48,995 | — | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — | — |
| 2019 | MIN4 | 46,287 | 42,738 | -8,180 | -9,233 | 57,140 | 365 |
| 2019 | MAX4 | 53,351 | 50,110 | -0,132 | -1,979 | 54,892 | 365 |
| 2019 | RANGE4 | 50,554 | 46,953 | -4,235 | -3,154 | 55,046 | 365 |
| 2019 | BODY4 | 48,811 | 44,346 | -4,651 | -7,394 | 53,615 | 365 |
| 2019 | AMB4 | 48,811 | 45,355 | -6,525 | -6,152 | 53,931 | 365 |
| 2019 | MIN-ABS | 43,973 | 40,884 | -8,727 | -10,947 | 56,141 | 365 |
| 2019 | MIN-LAG1 | 55,593 | 49,799 | -1,903 | -2,242 | 56,039 | 365 |
| 2019 | MIN-LAG7 | 50,490 | 45,000 | -6,699 | -5,322 | 53,480 | 365 |
| 2019 | MIN-ROT | 50,325 | 45,533 | -6,504 | -4,765 | 55,773 | 365 |
| 2019 | RATIO4 | 48,811 | 45,355 | -6,525 | -6,152 | 53,931 | 365 |
| 2020–21 | LAST | 57,362 | — | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — | — |
| 2020–21 | MIN4 | 52,058 | 49,106 | -9,785 | -4,777 | 57,362 | 731 |
| 2020–21 | MAX4 | 47,440 | 44,919 | -13,370 | -8,857 | 57,362 | 731 |
| 2020–21 | RANGE4 | 50,372 | 47,739 | -9,713 | -5,790 | 57,362 | 731 |
| 2020–21 | BODY4 | 51,830 | 49,367 | -8,926 | -4,296 | 57,362 | 731 |
| 2020–21 | AMB4 | 54,684 | 51,580 | -5,078 | -1,840 | 57,362 | 731 |
| 2020–21 | MIN-ABS | 53,333 | 50,775 | -7,334 | -2,767 | 57,362 | 731 |
| 2020–21 | MIN-LAG1 | 51,552 | 49,020 | -9,245 | -5,434 | 57,362 | 731 |
| 2020–21 | MIN-LAG7 | 48,847 | 46,086 | -12,505 | -7,486 | 57,362 | 731 |
| 2020–21 | MIN-ROT | 47,167 | 44,602 | -14,853 | -9,636 | 57,868 | 731 |
| 2020–21 | RATIO4 | 54,684 | 51,580 | -5,078 | -1,840 | 57,362 | 731 |

## Lecture
2020–21 : LAST 57,362 %, MIN4 52,058 %, RANGE4 50,372 %. MIN corrige 161 erreurs mais détruit 196 réussites (classe 0 : 62/99 ; classe 1 : 99/97). Borne de différence −9,785 points vs LAST, −4,777 vs COUNT8, −2,085 vs RANGE. Tous les états MIN ont un support TRAIN+CAL (731/731), donc la faible capacité n'est pas un manque d'appui. 229 codes différents de RANGE, 305 MAX, 40 MIN-ABS, 534 AMB. AMB4 54,684 %, borne +1,379 contre RANGE uniquement, −5,078 LAST. Neuf bras ont un plafond dual égal à LAST dans cette fenêtre, rotation 57,868 %. 

Meilleure BA : MIN-LAG1 55,593 % en 2019, puis 51,552 % en 2020–21; le gain nominal ne se transporte pas et les bornes vs LAST/COUNT sont déjà négatives en 2019. Maximum plafond dual 59,685 % (MIN-LAG7 2018), score réel 51,515 %. 6/60 bornes positives LAST, toutes 2015, 1/60 COUNT8 (témoin retard 2017), 0/60 positives simultanément. Aucun plafond dual à 60 %. Ne pas retuner. La longueur minimale et l'ambiguïté d'ordre apportent des codes mais aucune information directionnelle robuste dans cette représentation.

Références gelées CUT/TWIN non comparées par origine (pas de vecteurs exacts). Exploration pré-2022, pas de validation confirmatoire, pas de rentabilité déduite. Aucune réserve ouverte.
