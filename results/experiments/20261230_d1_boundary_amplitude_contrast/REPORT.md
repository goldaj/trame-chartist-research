# Amplitudes frontales BTC J1 — grammaire à front commun

**Verdict : non promu.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/tree/2c6673706f166aca1b928a23d8334d0a1ab658e9/results/experiments/20261230_d1_boundary_amplitude_contrast/), 72/72 BA du parent identiques, 48 scores nouveaux, 120 évaluations/rejeux. Une amplitude relative distincte à même rang se construit, mais le seul double gain de 2019 est exactement dupliqué par réversion, puis disparaît. Réserve fermée.

## BTC récent (2020–21)

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Soutien double /731 | R/D vs LAST | Plafond libre % | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — | — | — |
| END-AMP | 51,442 | -9,533 | -4,651 | 731 | 100/152 | 57,362 | 57,362 |
| MID-AMP | 53,480 | -6,473 | -2,761 | 711 | 67/110 | 57,438 | 57,362 |
| SIGNED-AMP | 54,650 | -5,032 | -1,940 | 706 | 61/82 | 57,680 | 57,680 |
| FLUX-AMPMAG | 50,464 | -10,960 | -6,210 | 689 | 146/189 | 58,471 | 57,362 |
| AMP-PAIR | 52,459 | -8,517 | -4,296 | 687 | 135/159 | 57,362 | 57,362 |
| ROT-AMP | 51,475 | -9,731 | -5,114 | 731 | 152/193 | 57,362 | 57,362 |
| LAG-AMP | 47,817 | -13,982 | -9,075 | 731 | 150/217 | 57,680 | 57,680 |
| REV-AMP | 51,442 | -9,533 | -4,651 | 731 | 100/152 | 57,362 | 57,362 |

344/731 codes END-AMP/rang différents, 445/731 END-AMP/MID-AMP ; 235/140/0/126/230 cases END-AMP. END-AMP 100R/152D (classe0 66R41D, classe1 34R111D) : le plafond exact LAST même sur soutien complet. MID-AMP 67R110D dont classe0 64R2D et classe1 3R108D, contraste plutôt asymétrique. FLUX-AMPMAG produit 146R189D, plafond soutenu LAST malgré plafond libre 58,471 %. Le meilleur score récent SIGNED-AMP 54,650 %, lui-même inférieur à LAST 57,362 %. Ni le rang ni l'amplitude ne mettent en évidence une répartition durable des réparations.

## Transport chronologique

| Fenêtre | LAST | COUNT8 | END-AMP | MID-AMP | SIGNED-AMP | FLUX-AMPMAG | AMP-PAIR | ROT-AMP | LAG-AMP | REV-AMP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 45,899 | 44,059 | 43,993 | 49,459 | 48,894 | 45,618 | 47,844 | 45,899 |
| 2016 | 46,932 | 54,954 | 45,348 | 46,932 | 47,005 | 47,509 | 50,678 | 52,857 | 49,625 | 45,348 |
| 2017 | 53,403 | 49,180 | 52,282 | 50,023 | 50,044 | 45,923 | 49,488 | 52,527 | 53,033 | 52,282 |
| 2018 | 55,632 | 51,347 | 48,875 | 53,772 | 51,563 | 46,677 | 49,233 | 54,493 | 50,767 | 48,875 |
| 2019 | 48,995 | 50,239 | 56,138 | 54,134 | 51,935 | 49,712 | 51,806 | 49,310 | 45,770 | 56,138 |
| 2020–21 | 57,362 | 52,992 | 51,442 | 53,480 | 54,650 | 50,464 | 52,459 | 51,475 | 47,817 | 51,442 |

2/48 alias LAST, 6/48 bornes positives LAST, 2/48 COUNT8, 2/48 les deux mais **une seule règle indépendante** : END-AMP 2019 56,138 %, bornes +1,380/+1,663 ; REV-AMP donne exactement les mêmes décisions dans les 6 fenêtres (relabel). Cette règle chute à 51,442 % en 2020–21. 0/48 BA ≥60 %. Plus grand plafond soutenu 59,846 % (FLUX-AMPMAG 2015, réel 49,459 %,310/365 support), libre 61,477 % sur 2019 (réel 49,712 %, soutenu 59,233 % sur 347/365). Les plafonds ne sont pas un sélecteur causal. Aucun retuning. CUT 55,308 % H1 et TWIN 56,317 % J1 uniquement descriptifs sans vecteurs appariés.

## Contrôles

19 683 fixtures, contre-exemple à rang identique, invariance à échelle positive entière, réversion et miroir ; 116 préfixes recalculés sans suffixe. FNV source 8bc16902c74ab2e0, 3 653 jours de 2012 à 2021 uniquement. Deux replays V8 identiques : 15,837 s et 16,056 s, FNV des agrégats `23a7eb9e900d8e21`. Code et agrégats publiés ; aucune prédiction individuelle, aucun prix, aucune lecture de la réserve 2022–26, aucun ordre ni conseil financier.
