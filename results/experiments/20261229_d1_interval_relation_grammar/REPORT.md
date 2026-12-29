# J1 — Grammaire d'intervalles (extrêmes des bougies closes)

**Résultat négatif.** La topologie relative entre deux plages OHLC contient un état différent de la largeur ou de la forme seule, mais ne bat pas le témoin LAST. ALT-REL (renommage bijectif par échange des deux intervalles, nommé REL-SWAP dans le code) reproduit exactement REL : ce n'est pas un témoin empirique de l'ordre.

[Protocole avant test](PROTOCOL.md), commit aa656f05258572ba85667ac9734bb1e0bbb7de6c. Même source, FNV64, dates et cible que [parent](../20261229_d1_cal_envelope_screen/REPORT.md). 441 fixtures couvrant les 14 états, translation commune invariante et échange 12−k, dégénérés conservés. 116 contrôles préfixe, 12/12 BA LAST/COUNT8 parent exactes, 6/6 suites de décisions REL-SWAP identiques. Deux replays JSON exacts 3,846 et 3,713 s, JS synchrone Dot. Réserve fermée.

| TEST | n | LAST | COUNT8 | REL | SHAPE | WIDTH | CENTER | COARSE | OLDER | Borne REL vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 44,723 | 46,349 | 49,223 | 44,754 | 44,341 | 46,173 | -3,864 |
| 2016 | 366 | 46,932 | 54,954 | 48,205 | 48,233 | 47,647 | 45,485 | 46,932 | 49,799 | -0,533 |
| 2017 | 365 | 53,403 | 49,180 | 50,610 | 46,657 | 48,825 | 49,992 | 50,000 | 50,378 | -7,106 |
| 2018 | 365 | 55,632 | 51,347 | 50,909 | 52,107 | 52,796 | 54,541 | 55,632 | 54,429 | -9,285 |
| 2019 | 365 | 48,995 | 50,239 | 50,428 | 50,669 | 52,966 | 48,768 | 48,995 | 49,276 | -1,730 |
| 2020–21 | 731 | 57,362 | 52,992 | 52,720 | 49,261 | 50,326 | 56,103 | 57,362 | 48,430 | -8,210 |

**Lecture appariée.** En 2020–21 REL atteint 52,720 %, sous LAST 57,362 (110 réparations,145 dommages, borne −8,210 pp). Au lieu de 49,261 pour SHAPE, REL gagne +3,459 pp (borne +0,467 ; 247 décisions différentes), et face à OLDER 48,430 gagne +4,290 (borne +1,203 ; 376 décisions différentes). Cependant CENTER (simple ordre des centres) vaut 56,103 %, et la borne de REL face à CENTER est −6,180 pp. En 2017, REL améliore aussi SHAPE (borne +0,421) mais reste sous LAST. Aucune fenêtre avec borne positive REL vs LAST ; 2019 50,428 vs 48,995, borne −1,730. Les gains isolés contre contrôles n'établissent ni transport ni avantage directionnel.

**Information vs décision.** Récent REL et SHAPE donnent des codes différents sur417/731 (57,05 %), des choix différents sur247 (33,79 %). REL et OLDER : 498 codes différents, 376 décisions. REL-SWAP : 731 codes différents, zéro décision. Les comptes sont des marges (pas intersection). REL a 21 codes TRAIN,9 TEST et zéro inédit ; OLDER un cas inédit. Les 4 dégénérés 2015 restent inclus dans le dénominateur, 4 inédits REL. COARSE n'a que 2 codes TEST dans cinq des six fenêtres, et dans quatre d'entre elles ses décisions reproduisent EXACTEMENT LAST ; 2017 donne une constante à 50 % BA. Une relation de recouvrement quasi constante ne permet pas de sélectionner les erreurs. Aucun score n'atteint 60 %, aucun résultat confirmatoire, pas de nouveau seuil, pas de poids ni prix ni prévision par origine publié. TWIN gelé descriptif seulement. Ne pas retuner les relations d'extrémités ; chercher un signal réellement distinct.

**Comptage :** 54 scores TEST, dont 12 parent rejoués, 6 témoins bijectifs REL-SWAP et 36 autres bras. Deux replays ne créent pas un lot supplémentaire.
