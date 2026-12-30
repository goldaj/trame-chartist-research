# Retour causal du label sur le flux de rang J1

**Verdict : non promu.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/tree/9bac1b8156508b8b23364611018621ea72a572ae/results/experiments/20261230_d1_rank_boundary_online_feedback). L'idée de Jason de réapprendre chaque vraie réponse après la fermeture de la bougie est ici appliquée au flux frontal. 72/72 scores parent [flux de rang](../20261230_d1_rank_boundary_flux/REPORT.md) reproduits ; 144 scores de modes supplémentaires, 108 effectivement mis à jour, 36 gels TRAIN+CAL. Aucun accès à la réserve.

## BTC récent (2020–21)

| Token | Mode | BA % | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Borne gain propre gel (pp) | Soutien /731 | R/D vs propre gel |
|---|---|---:|---:|---:|---:|---:|---:|
| LAST | FROZEN-TC | 57,362 | 0,000 | 1,056 | 0,000 | 731 | 0/0 |
| COUNT8 | FROZEN-TC | 53,069 | -7,757 | -0,397 | 0,000 | 731 | 0/0 |
| ABS-FLUX | FROZEN-TC | 50,473 | -10,775 | -6,727 | 0,000 | 731 | 0/0 |
| SIGNED-FLUX | FROZEN-TC | 52,052 | -10,078 | -5,339 | 0,000 | 731 | 0/0 |
| ABS-PAIR | FROZEN-TC | 50,682 | -11,002 | -6,361 | 0,000 | 731 | 0/0 |
| JOINT | FROZEN-TC | 50,645 | -10,942 | -6,147 | 0,000 | 731 | 0/0 |
| LAST | EXPAND | 57,362 | 0,000 | 1,056 | 0,000 | 731 | 0/0 |
| COUNT8 | EXPAND | 53,069 | -7,757 | -0,397 | 0,000 | 731 | 0/0 |
| ABS-FLUX | EXPAND | 52,172 | -7,968 | -4,699 | -0,698 | 731 | 59/57 |
| SIGNED-FLUX | EXPAND | 53,562 | -6,977 | -3,084 | -1,710 | 731 | 114/93 |
| ABS-PAIR | EXPAND | 51,224 | -9,734 | -5,321 | -1,256 | 731 | 39/30 |
| JOINT | EXPAND | 50,844 | -9,852 | -5,556 | -2,564 | 731 | 82/81 |
| LAST | ROLL180 | 57,362 | 0,000 | 1,056 | 0,000 | 731 | 0/0 |
| COUNT8 | ROLL180 | 51,953 | -8,464 | -4,880 | -5,021 | 731 | 163/167 |
| ABS-FLUX | ROLL180 | 51,975 | -7,869 | -4,741 | -2,205 | 652 | 184/174 |
| SIGNED-FLUX | ROLL180 | 54,984 | -6,329 | -1,414 | -1,585 | 612 | 179/150 |
| ABS-PAIR | ROLL180 | 54,233 | -5,264 | -1,973 | -0,518 | 278 | 194/163 |
| JOINT | ROLL180 | 56,038 | -4,150 | -0,607 | 1,050 | 473 | 191/151 |
| LAST | DELAY7 | 57,362 | 0,000 | 1,056 | 0,000 | 731 | 0/0 |
| COUNT8 | DELAY7 | 51,347 | -8,885 | -5,478 | -5,506 | 731 | 157/167 |
| ABS-FLUX | DELAY7 | 51,828 | -8,209 | -4,967 | -2,503 | 646 | 188/178 |
| SIGNED-FLUX | DELAY7 | 54,206 | -6,741 | -2,196 | -2,306 | 612 | 177/154 |
| ABS-PAIR | DELAY7 | 54,007 | -5,515 | -2,301 | -0,463 | 273 | 193/164 |
| JOINT | DELAY7 | 55,661 | -4,314 | -0,597 | 0,957 | 469 | 194/157 |

JOINT ROLL180 : 56,038 % vs son gel 50,645 %, borne gain +1,050 pp, 191 réparations/151 dommages (classe 0 : 82R/67D, classe 1 : 109R/84D), 473/731 soutenues. Mais contre LAST TRAIN 57,362 %, 77R/85D et borne −4,150 points ; contre COUNT8 borne −0,607. Le témoin à réponse retardée (DELAY7) fait 55,661 %, borne +0,957 propre gel, ce qui ne permet pas d'attribuer le gain à la seule actualité du label. SIGNED-FLUX ROLL180 54,984 %, borne −1,585 vs gel. ABS-PAIR ROLL180 54,233 %, support 278/731, ne franchit pas le témoin. LAST est exactement identique sur les quatre modes en période récente.

## Six fenêtres (BA %)

| Année | EXP LAST | EXP COUNT | EXP ABS | EXP SIGNED | EXP PAIR | EXP JOINT | ROLL LAST | ROLL COUNT | ROLL ABS | ROLL SIGNED | ROLL PAIR | ROLL JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 43,310 | 56,721 | 46,186 | 43,776 | 46,467 | 50,242 | 55,941 | 53,880 | 54,030 | 51,836 | 53,216 | 53,581 |
| 2016 | 51,026 | 55,256 | 46,548 | 48,819 | 49,670 | 49,625 | 50,952 | 50,888 | 52,344 | 50,733 | 52,253 | 52,463 |
| 2017 | 48,317 | 49,379 | 47,630 | 43,972 | 51,865 | 46,615 | 49,270 | 54,264 | 50,729 | 47,534 | 54,169 | 43,816 |
| 2018 | 50,140 | 53,218 | 44,268 | 49,793 | 52,517 | 49,327 | 52,053 | 51,051 | 49,676 | 49,176 | 50,387 | 49,923 |
| 2019 | 51,005 | 50,506 | 54,380 | 51,369 | 54,345 | 50,858 | 49,575 | 47,166 | 53,032 | 46,667 | 50,923 | 52,401 |
| 2020–21 | 57,362 | 53,069 | 52,172 | 53,562 | 51,224 | 50,844 | 57,362 | 51,953 | 51,975 | 54,984 | 54,233 | 56,038 |

13/108 modes actualisés avec borne positive contre leur propre gel ; un seul double positif LAST+COUNT8, ABS-PAIR EXPAND 2019 (54,345 % ; +0,197 et +0,038 pp), mais borne −1,180 pp contre son gel. 0/108 positifs contre les trois. COUNT8 FROZEN-TC 2015 double positif 56,571 %, non actualisé. Aucun des 144 scores ≥60 %. Le plus haut flux est JOINT ROLL180 récent ; il ne dépasse pas LAST. Les références CUT H1 55,308 % et TWIN J1 56,317 % demeurent descriptives faute de vecteurs exacts appariés.

## Contrôles et reproduction

19 683 fixtures de mots ternaires et 116 préfixes. 120 coupes de séquences et perturbations des labels non encore disponibles (incluant le label courant), aucune divergence ; cohérence des histogrammes, prédiction faite avant ajout de la vraie réponse. Deux V8 indépendants identiques : 18.006 s et 17.519 s, FNV-1a 64 `66da7241de66a2de` sur JSON sans LF terminal. Même CSV Bitstamp 2012–21 lignes 1–3654 FNV 8bc16902c74ab2e0, graines et fenêtres parent. `node run.js <CSV-2012-2021-préfixe>`, un CPU, 60s maximum par calcul. Aucun prix, poids, prévision individuelle, compte, ordre ou conclusion financière. Ne pas retuner.
