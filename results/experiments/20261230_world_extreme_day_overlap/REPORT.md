# Coïncidence des jours extrêmes entre actif et pairs — WORLD D1

**Verdict : non promu.** [Protocole et code gelés avant calcul](https://github.com/goldaj/trame-chartist-research/tree/1fdae18c2102da8055146d9e8ea736fa95690bfa/results/experiments/20261230_world_extreme_day_overlap). La simultanéité des amplitudes ne donne pas une sélection directionnelle stable. 8 règles × 8 fenêtres = 64 nouveaux scores, plus 24 rejeux (24/24 BA exactes du [parent](../20261230_world_residual_half_motif_recurrence/REPORT.md)). Toutes les dates appariées, 148 TRAIN, 365/731 TEST par actif ; séries publiques Bitstamp strictement antérieures à 2022, 16 empreintes validées. Réserve fermée.

## Résultat détaillé BTC 2020–21

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT (pp) | Soutien /731 | R/D vs LAST | Plafond libre % | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT | 57,365 | — | — | — | — | — | — |
| RES-Q | 57,362 | 0,000 | -2,303 | 731 | 0/0 | 57,362 | 57,362 |
| OVERLAP | 57,362 | 0,000 | -2,303 | 600 | 0/0 | 58,609 | 57,362 |
| OWN-SUM | 51,374 | -9,028 | -9,386 | 731 | 87/129 | 57,362 | 57,362 |
| PEER-SUM | 54,516 | -5,843 | -5,699 | 731 | 53/86 | 57,362 | 57,362 |
| INTER-SUM | 54,801 | -4,652 | -4,970 | 723 | 39/67 | 57,537 | 57,362 |
| JOINT | 53,997 | -4,900 | -6,121 | 471 | 27/45 | 58,609 | 57,362 |
| OVERLAP-ROT | 52,885 | -9,415 | -8,894 | 633 | 133/154 | 57,362 | 57,362 |
| PEER-SUM-ROT | 57,362 | 0,000 | -2,303 | 731 | 0/0 | 57,362 | 57,362 |
| PEER-SUM-LAG7 | 57,362 | 0,000 | -2,303 | 731 | 0/0 | 57,362 | 57,362 |

OVERLAP ne modifie aucune décision du témoin même si 600 origines sont soutenues. OWN-SUM modifie 216 décisions (87 réparations,129 dommages). PEER-SUM en modifie 139 (53 réparations,86 dommages) ; par classe 0 : 53 réparations/0 dommages, classe 1 : 0/86. INTER-SUM 723/731 soutenues, 8 intersections vides ou non certifiées. Sur ce lot, aucune ambiguïté de certificat de recouvrement, signe cible ou signe pairs ; pas de retuning des égalités pour augmenter artificiellement les états. JOINT subdivise le soutien sans relever le plafond soutenu, même si libre 58,609 %. Les deux placebos PEER-SUM-ROT et PEER-SUM-LAG7 retombent exactement sur LAST sur BTC récent.

## Transport des quatre actifs

| Actif/période | LAST % | COUNT % | OVERLAP % | OWN-SUM % | PEER-SUM % | INTER-SUM % | JOINT % | O-ROT % | P-ROT % | P-LAG7 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51,005 | 51,651 | 51,005 | 45,172 | 50,786 | 47,978 | 48,996 | 52,388 | 51,005 | 51,005 |
| BTC 2020–2021 | 57,362 | 57,365 | 57,362 | 51,374 | 54,516 | 54,801 | 53,997 | 52,885 | 57,362 | 57,362 |
| ETH 2019–2019 | 56,510 | 52,652 | 54,191 | 48,829 | 54,666 | 48,868 | 52,797 | 51,541 | 52,922 | 52,642 |
| ETH 2020–2021 | 55,271 | 57,356 | 52,131 | 45,876 | 51,462 | 46,152 | 50,724 | 54,472 | 51,972 | 53,250 |
| XRP 2019–2019 | 58,100 | 56,267 | 56,320 | 53,906 | 58,100 | 54,525 | 53,084 | 56,689 | 43,929 | 58,100 |
| XRP 2020–2021 | 56,684 | 55,998 | 55,412 | 54,921 | 56,684 | 52,593 | 52,823 | 55,344 | 50,390 | 56,684 |
| LTC 2019–2019 | 53,709 | 54,557 | 51,517 | 55,023 | 53,709 | 53,709 | 54,377 | 52,462 | 51,186 | 53,709 |
| LTC 2020–2021 | 53,245 | 51,372 | 48,036 | 52,000 | 53,245 | 53,245 | 51,592 | 51,481 | 51,420 | 53,245 |

16/64 alias décisionnels LAST. 0/64 borne positive contre LAST, 0/64 contre COUNT, 0/64 BA ≥60 %. Maximum BA 58,100 % (XRP 2019, PEER-SUM). Maximum plafond soutenu 58,100 % (XRP 2019) ; plafond libre 60,920 % OVERLAP/JOINT sur XRP 2019, non réalisable faute de soutien à l'origine. Pas de transfert robuste. Les scores gelés CUT H1 55,308 % et TWIN J1 56,317 % ne sont pas rejoués ici faute de vecteurs exacts appariés.

## Contrôles de reproductibilité

- 6 561 fixtures de recouvrement/certificat (deux vecteurs ternaires de 4, panier 2) ; renversement simultané, échelle positive, symétrie du recouvrement et cardinalité.
- 188 préfixes recalculés sans suffixe, aucun écart ; 16 SHA, calendrier UTC, ordre et cohérence OHLC vérifiés ; trois bornes LTC hors année exclues comme dans le parent.
- Deux exécutions indépendantes identiques bit à bit : 2,741 s et 3,140 s, Python 3.12.16, NumPy 2.3.5, BLAS/OMP/MKL à un thread, timeout 60 s. SHA-256 de la sortie locale indentée (le JSON publié reprend les mêmes agrégats, sérialisation différente) `3dee09072bd8966177b5833763ffcec61600885b1e455b3cbf65b509c51c6426`.
- `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`
- Le fichier JSON ne contient que les agrégats, pas de prix, de poids ni de prévisions individuelles. Aucun contact avec un compte/bot, aucune simulation financière. Résultat exploratoire négatif, laisser cette famille sans optimisation de seuil.
