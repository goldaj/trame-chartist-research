# J+1 — Le décalage entre mèches et corps ne transporte pas la direction

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Gel préalable `c2428e486ce1b299191366319bb560dbf2f3d075`. 324/324 BA parent identiques, 36 nouveaux scores, 360 scores/rejeux. 20 bougies synthétiques, 6 561 mots, distinctions des rotations 4 852/4 732/5 120, 116 préfixes inchangés. Deux exécutions identiques (34,098 et 37,006 s, empreinte FNV-1a JSON compact `7e58c9573884fc3d`).

| Fenêtre | Bras | BA % | Borne basse absolue % | R/D vs LAST | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Plafond double support % |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | TAIL-LEADS-BODY | 50,688 | 47,260 | 83/60 | 0,754 | -10,101 | 54,909 |
| 2015 | TAIL-LEADS-BODY-ROT | 52,865 | 48,880 | 122/91 | 2,373 | -6,928 | 58,317 |
| 2015 | BODY-LEADS-TAIL | 49,211 | 44,710 | 43/24 | 2,139 | -12,222 | 57,157 |
| 2015 | BODY-LEADS-TAIL-ROT | 48,463 | 43,558 | 37/21 | 0,279 | -13,782 | 56,195 |
| 2015 | TAIL-BODY-NET | 49,443 | 45,659 | 55/36 | 1,877 | -11,850 | 58,518 |
| 2015 | TAIL-BODY-NET-ROT | 49,459 | 45,360 | 53/34 | 0,786 | -11,325 | 57,938 |
| 2016 | TAIL-LEADS-BODY | 52,381 | 49,072 | 50/24 | 2,085 | -6,908 | 55,027 |
| 2016 | TAIL-LEADS-BODY-ROT | 50,101 | 45,464 | 60/55 | -2,708 | -9,920 | 55,339 |
| 2016 | BODY-LEADS-TAIL | 46,795 | 42,918 | 43/46 | -2,952 | -12,794 | 55,723 |
| 2016 | BODY-LEADS-TAIL-ROT | 46,557 | 42,727 | 65/78 | -4,049 | -14,436 | 55,467 |
| 2016 | TAIL-BODY-NET | 47,995 | 44,114 | 10/9 | -0,366 | -12,537 | 55,266 |
| 2016 | TAIL-BODY-NET-ROT | 49,588 | 44,716 | 40/33 | -0,169 | -10,966 | 55,485 |
| 2017 | TAIL-LEADS-BODY | 52,823 | 48,836 | 62/51 | -4,871 | -2,942 | 57,504 |
| 2017 | TAIL-LEADS-BODY-ROT | 54,829 | 50,664 | 94/99 | -4,238 | 0,216 | 56,551 |
| 2017 | BODY-LEADS-TAIL | 51,867 | 47,454 | 69/78 | -5,711 | -4,122 | 54,524 |
| 2017 | BODY-LEADS-TAIL-ROT | 47,090 | 43,310 | 79/105 | -10,579 | -7,571 | 53,417 |
| 2017 | TAIL-BODY-NET | 51,101 | 46,218 | 39/42 | -6,475 | -5,965 | 55,047 |
| 2017 | TAIL-BODY-NET-ROT | 50,498 | 45,029 | 82/103 | -9,098 | -5,799 | 54,861 |
| 2018 | TAIL-LEADS-BODY | 55,157 | 52,087 | 99/101 | -5,533 | -0,318 | 57,102 |
| 2018 | TAIL-LEADS-BODY-ROT | 46,851 | 43,478 | 66/98 | -13,754 | -8,986 | 55,632 |
| 2018 | BODY-LEADS-TAIL | 52,933 | 49,047 | 40/50 | -6,309 | -2,030 | 57,582 |
| 2018 | BODY-LEADS-TAIL-ROT | 50,515 | 47,643 | 44/61 | -7,467 | -4,243 | 56,360 |
| 2018 | TAIL-BODY-NET | 46,280 | 42,960 | 91/127 | -14,498 | -9,377 | 56,295 |
| 2018 | TAIL-BODY-NET-ROT | 48,295 | 44,339 | 75/101 | -11,947 | -7,088 | 58,683 |
| 2019 | TAIL-LEADS-BODY | 54,526 | 49,989 | 87/69 | 0,221 | -1,082 | 56,706 |
| 2019 | TAIL-LEADS-BODY-ROT | 47,349 | 43,725 | 97/103 | -6,304 | -7,587 | 53,235 |
| 2019 | BODY-LEADS-TAIL | 52,786 | 48,663 | 104/89 | -2,000 | -2,719 | 53,484 |
| 2019 | BODY-LEADS-TAIL-ROT | 50,002 | 47,857 | 100/101 | -3,296 | -4,913 | 55,179 |
| 2019 | TAIL-BODY-NET | 51,438 | 47,449 | 39/30 | -1,143 | -4,220 | 59,100 |
| 2019 | TAIL-BODY-NET-ROT | 48,996 | 44,925 | 51/50 | -4,307 | -6,771 | 54,264 |
| 2020–21 | TAIL-LEADS-BODY | 42,516 | 39,491 | 183/292 | -20,091 | -14,597 | 58,339 |
| 2020–21 | TAIL-LEADS-BODY-ROT | 50,976 | 48,098 | 119/155 | -10,504 | -5,868 | 57,362 |
| 2020–21 | BODY-LEADS-TAIL | 53,029 | 50,101 | 129/167 | -7,810 | -3,426 | 57,362 |
| 2020–21 | BODY-LEADS-TAIL-ROT | 53,002 | 50,495 | 81/120 | -7,480 | -2,977 | 57,362 |
| 2020–21 | TAIL-BODY-NET | 45,525 | 42,982 | 160/239 | -16,474 | -11,145 | 59,813 |
| 2020–21 | TAIL-BODY-NET-ROT | 49,671 | 46,230 | 199/253 | -12,775 | -7,715 | 57,543 |

Sur 731 jours récents, LAST ajusté TRAIN 57,362 %, COUNT8 52,992 %. **TAIL-LEADS-BODY tombe à 42,516 %** (50,976 % pour sa rotation), 183 réparations/292 dégradations ; borne −20,091 points vs LAST, −14,597 COUNT8, −12,260 rotation. Même avec couverture double complète, plafond rétrospectif 58,339 %. Le sens inverse donne 53,029 %, quasi égal au témoin à 53,002 %. Le contraste net atteint seulement 45,525 % ; son plafond de 59,813 % n'est pas une prédiction et reste sous 60 %. Les 475 changements du premier vrai bras ne constituent pas une progression : classe0 86 R/133 D ; classe1 97 R/159 D. L'impossibilité ici de tirer profit du signal tient à la qualité de correction, pas au manque de cellules vues.

Maximum réel 55,157 % (TAIL-LEADS-BODY, 2018), maximum plafond double 59,813 % (TAIL-BODY-NET, 2020–21, réel 45,525 %). 8/36 bornes positives LAST, 1/36 COUNT8, 0/36 les deux ; 0/36 alias LAST. Aucune BA ou plafond double à 60 %. Les rares gains isolés sur anciennes fenêtres ne se transportent pas. Ne pas inverser le candidat après lecture du résultat ni choisir la rotation comme nouvelle stratégie. TWIN descriptif gelé 56,317 %, non apparié. Réserve 2022–26 fermée ; aucun résultat financier déduit.
