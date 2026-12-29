# Ensemble de codes de barrière H+1

**Verdict : ambiguïté intérieure réelle, pas de signal directionnel robuste.** Protocole avant analyse `2bc3617abe0efe19a42d0f705dd3fa097a3c08ce`; correction de sérialisation des scalaires NumPy uniquement après sortie interrompue sans score `6b53d1a562d0d4befa88f2e35c832167bc37b135`. 16/16 SHA, 6562 fixtures, 364 préfixes; deux replays identiques 2,33/2,15 s, SHA-256 `bb05c10b0a841a217a7533464ab986ae98440aa47536eb25cbd65132b6707242`. 24 scores : 4 replays de LAST et COUNT (le COUNT des huit derniers signes est bien identique au lot H1 d'épisodes), 20 nouveaux.

| Fenêtre | Lecture | Plusieurs codes | Code intérieur hors grille | Faux certificat END | Fit partagé modifie choix nominal |
|---|---|---:|---:|---:|---:|
| 2019AugSep | REAL | 226 | 17 | 1 | 14 |
| 2019AugSep | ROT | 312 | 20 | 2 | 16 |
| 2019NovDec | REAL | 253 | 13 | 1 | 23 |
| 2019NovDec | ROT | 308 | 16 | 2 | 22 |


## 2019AugSep (1335 heures)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 54,954 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 55,268 | 4 | 0 | 0,078 | 0,000 | 0,000 |
| REAL-RAW | 54,460 | 2 | 9 | -0,944 | 0,000 | -0,744 |
| REAL-END | 54,968 | 2 | 2 | -0,278 | 0,216 | -0,228 |
| REAL-ALL | 54,968 | 2 | 2 | -0,278 | 0,216 | -0,228 |
| REAL-SHARED-NOM | 54,603 | 2 | 7 | -0,657 | -0,301 | -0,560 |
| REAL-SHARED-ALL | 54,811 | 0 | 2 | -0,298 | -0,110 | -0,298 |
| ROT-RAW | 54,768 | 4 | 7 | -0,581 | 0,000 | 0,000 |
| ROT-END | 54,968 | 2 | 2 | -0,216 | -0,103 | 0,000 |
| ROT-ALL | 54,968 | 2 | 2 | -0,216 | -0,103 | 0,000 |
| ROT-SHARED-NOM | 54,896 | 2 | 3 | -0,310 | -0,316 | 0,000 |
| ROT-SHARED-ALL | 54,954 | 0 | 0 | 0,000 | -0,212 | 0,000 |

## 2019NovDec (1335 heures)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57,019 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 57,022 | 1 | 1 | -0,149 | 0,000 | 0,000 |
| REAL-RAW | 56,895 | 10 | 12 | -0,621 | 0,000 | -0,366 |
| REAL-END | 56,585 | 3 | 9 | -0,856 | -0,696 | -0,600 |
| REAL-ALL | 56,585 | 3 | 9 | -0,856 | -0,696 | -0,600 |
| REAL-SHARED-NOM | 57,253 | 6 | 3 | -0,079 | -0,159 | -0,151 |
| REAL-SHARED-ALL | 57,101 | 3 | 2 | -0,219 | -0,368 | -0,299 |
| ROT-RAW | 56,819 | 9 | 12 | -0,704 | 0,000 | 0,000 |
| ROT-END | 56,806 | 3 | 6 | -0,525 | -0,407 | 0,000 |
| ROT-ALL | 56,806 | 3 | 6 | -0,525 | -0,407 | 0,000 |
| ROT-SHARED-NOM | 57,251 | 5 | 2 | -0,002 | -0,086 | 0,000 |
| ROT-SHARED-ALL | 57,172 | 2 | 0 | 0,000 | -0,180 | 0,000 |

Sur REAL 30 origines ont un code intérieur absent de la grille, deux faux certificats END ; sur ROT 36 et quatre respectivement. Aucune différence de scores END/ALL dans ces fenêtres (une unanimité trompeuse n'implique pas obligatoirement une décision différente du repère). REAL-END améliore RAW dans la première fenêtre (54,968 contre54,460, borne +0,216 pp), sans avantage robuste face à LAST ou ROT. En seconde, REAL-SHARED-NOM 57,253 vs LAST57,019 (6R3D, borne −0,079), et ROT-SHARED-NOM 57,251 (5R2D, borne −0,002). ROT-SHARED-ALL 57,172 (2R0D, borne 0), témoin négatif. La distinction robuste d'un code n'est pas la prévisibilité du prochain token ; lissage uniforme sur codes possibles n'est pas probabilité de la largeur. CUT gelé 55,308 % descriptif seulement, non apparié. Réserve fermée, aucune promotion ou retouche.
