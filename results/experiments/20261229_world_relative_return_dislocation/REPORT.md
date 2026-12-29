# Écart de rendement relatif à l'actif cible J+1

[Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Agrégats](metrics.json)

**Aucune amélioration robuste contre les repères.** 584/584 BA parent reproduites exactement, 64 nouvelles évaluations, 16 SHA, 625 nouvelles fixtures et 188 nouveaux préfixes causaux. Deux reprises byte-identiques 15,298 s et 15,660 s, SHA-256 `67ece0dde38c555d21a2f5816613ba6e315b049c1690d6dda99953a69d386e05` pour les fichiers de sortie identiques. 648 scores/rejeux, une seule estimation par bras comptée malgré la double reprise. 2019 et 2020–21 sur les quatre actifs, réserve fermée.

| Actif / fenêtre | LAST | REL-POS | POS-LAG7 | NEAR | FAR | NEAR-ROT | NEAR-LAG7 | REL-MEAN | REL-MEDIAN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51,005 | 51,005 | 51,273 | 49,824 | 50,307 | 51,237 | 51,004 | 51,005 | 51,005 |
| BTC 2020–2021 | 57,362 | 57,362 | 53,629 | 58,150 | 58,186 | 56,192 | 54,865 | 57,362 | 57,362 |
| ETH 2019–2019 | 56,510 | 56,116 | 52,620 | 53,101 | 52,661 | 55,315 | 54,766 | 43,138 | 56,510 |
| ETH 2020–2021 | 55,271 | 53,241 | 52,314 | 57,232 | 57,218 | 54,124 | 58,241 | 51,939 | 55,271 |
| XRP 2019–2019 | 58,100 | 48,688 | 58,100 | 54,894 | 55,483 | 55,739 | 57,360 | 58,100 | 50,400 |
| XRP 2020–2021 | 56,684 | 54,463 | 56,684 | 55,832 | 55,657 | 54,772 | 57,692 | 56,684 | 51,632 |
| LTC 2019–2019 | 53,709 | 49,309 | 51,779 | 52,793 | 55,165 | 55,293 | 56,877 | 52,620 | 52,365 |
| LTC 2020–2021 | 53,245 | 52,009 | 50,051 | 54,408 | 51,156 | 52,829 | 52,159 | 52,144 | 52,030 |

### BTC 2020–2021

| Bras | BA | Borne absolue | Borne vs LAST | Borne vs COUNT | Borne vs BODY | Borne vs VOL | R0/D0 | R1/D1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| REL-POS | 57,362 | 53,972 | 0,000 | -2,303 | -3,919 | -2,753 | 0/0 | 0/0 |
| REL-POS-LAG7 | 53,629 | 51,117 | -7,354 | -7,183 | -9,315 | -7,264 | 48/108 | 104/62 |
| NEAR | 58,150 | 55,250 | -1,247 | -1,221 | -2,638 | -1,016 | 37/10 | 11/37 |
| FAR | 58,186 | 55,355 | -0,830 | -0,854 | -2,400 | -1,136 | 22/14 | 13/16 |
| NEAR-ROT | 56,192 | 53,292 | -3,588 | -2,861 | -4,875 | -3,007 | 34/10 | 5/43 |
| NEAR-LAG7 | 54,865 | 52,015 | -4,997 | -4,263 | -5,972 | -4,691 | 33/17 | 9/48 |
| REL-MEAN | 57,362 | 53,972 | 0,000 | -2,303 | -3,919 | -2,753 | 0/0 | 0/0 |
| REL-MEDIAN | 57,362 | 53,972 | 0,000 | -2,303 | -3,919 | -2,753 | 0/0 | 0/0 |

Les codes NEAR diffèrent de FAR sur 165/731 journées récentes, de la rotation sur 200 et du retard sur 119. La position relative courante diffère du retard sur 533. Mais REL-POS, REL-MEAN et REL-MEDIAN reproduisent tous exactement LAST dans les deux fenêtres BTC. NEAR récent 58,150 % (37R10D non-hausse,11R37D hausse) et FAR 58,186 % : les deux battent leur témoin rotation en borne mais non LAST, COUNT, BODY ni VOL, et leur effet est négatif sur les dates 2019. La distance faible n'est pas meilleure que la distance élevée. ETH récent NEAR-LAG7 58,241 %, borne +0,295 point LAST mais −0,864 COUNT, −0,962 BODY et −1,714 VOL ; fenêtre 2019 négative. LTC NEAR récent 54,408 %, borne +1,338 COUNT et +1,119 VOL mais −0,994 LAST et négative rotation. 1/64 bornes positives LAST, 0/64 contre LAST+COUNT et 0/64 ≥60 %. Entre six et huit vecteurs distincts parmi huit dans les huit fenêtres. Aucun nouvel estimateur retenu ; aucune retouche.
