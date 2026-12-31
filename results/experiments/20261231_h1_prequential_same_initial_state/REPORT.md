# H+1 — retour préquentiel à état initial identique

**Résultat non promu.** Le retour de réponse après chaque bougie n'apporte ici aucun gain confirmé. Isoler l'état initial évite d'attribuer l'effet du volume d'apprentissage préalable à l'adaptation en test. Protocole figé avant calcul dans [PROTOCOL.md](PROTOCOL.md).

## Données et contrôle

16 fichiers horaires Bitstamp BTC/USD déjà accessibles, SHA-256 vérifiés par le [parent terminal](../20261231_h1_terminal_run_volume/run.py). TRAIN 4 215, CAL 4 416, deux fenêtres DEV 2019 de 1 335 origines chacune, redémarrage indépendant TRAIN+CAL. Aucune réserve 2022–2026 lue. Huit symboles historiques (dernières bougies terminées), pas de prévision de séquence ni utilisation du futur : chaque prévision est notée puis uniquement sa réponse effective est incorporée. Comparaison exacte à état initial identique, lissage et repli inchangés.

**20/20 scores TRAIN exacts** contre parent ; 364 contrôles de préfixe des caractéristiques, huit préfixes des décisions, deux tests de perturbation du premier label et deux égalités première prévision gel/online, mêmes fenêtres. Deux exécutions 2,634 s et 2,507 s, résultats identiques octet pour octet, SHA-256 de a.json `044a330c84b83cd08de5e58e8e797b13843f216001c8ca4e25065ec175606631`. Le résultat agrégé [scores.json](scores.json) ne contient ni prix ni décisions individuelles.

## Résultats

BA en %, écarts/bornes en points de pourcentage. Borne inférieure descriptive unilatérale à 95 %, 1 000 blocs circulaires de 24 h. R/D : réparations/dégradations, en ligne vs gel étendu.

| DEV 2019 | Alphabet | TRAIN figé | TRAIN+CAL figé | Online | Δ feedback | Borne feedback | R/D | Borne vs LAST online | Borne vs COUNT online |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| août–sept. | LAST | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | COUNT8 | 55,268 | 55,340 | 55,340 | 0,000 | 0,000 | 0/0 | 0,146 | 0,000 |
| août–sept. | SIGNED | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | ABS | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-REL | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-REL-ROT | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-SLOPE | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-SLOPE-ROT | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-EXCESS | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| août–sept. | RUN-EXCESS-ROT | 54,954 | 54,954 | 54,954 | 0,000 | 0,000 | 0/0 | 0,000 | -0,712 |
| nov.–déc. | LAST | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | COUNT8 | 57,022 | 56,870 | 56,946 | 0,076 | 0,000 | 1/0 | -0,300 | 0,000 |
| nov.–déc. | SIGNED | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | ABS | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-REL | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-REL-ROT | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-SLOPE | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-SLOPE-ROT | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-EXCESS | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |
| nov.–déc. | RUN-EXCESS-ROT | 57,019 | 57,019 | 57,019 | 0,000 | 0,000 | 0/0 | 0,000 | -0,093 |

- Dix alphabets, vingt comparaisons d'apprentissage en ligne, **19/20 strictement les mêmes décisions que le gel étendu**. Seul COUNT8 novembre–décembre répare une hausse ; aucun dommage, gain +0,076 point et borne nulle. Ce n'est pas une validation. 
- COUNT8 août–septembre : 55,268 → 55,340 % par extension initiale, puis inchangé. Novembre–décembre : 57,022 → 56,870 → 56,946 %, deux hausses dégradées par l'extension puis une réparée ; LAST 57,019 %. Les six variants terminaux et SIGNED/ABS restent égaux à LAST sur chaque fenêtre. Aucune borne positive du feedback, aucune du gel étendu par rapport à TRAIN, aucun score conjointement supérieur aux deux témoins ni ≥60 %.
- Les témoins utilisent la même famille de règles et les mêmes jours ; ils ne sont pas un contrôle indépendant de CUT. Exhaustivité uniquement sur ce petit panel et seuil, pas sur les modèles adaptatifs en général. Les blocs décrivent ces dates, aucune inférence hors période ni ajustement rétrospectif.

**Compteur : 60 évaluations/rejeux, dont 20 relectures des statiques et 40 nouvelles évaluations de politiques (20 gel étendu,20 online), zéro nouvel alphabet.** Suite : tester une politique récente réellement capable de modifier ses décisions sans exploiter les réponses futures, plutôt que multiplier les comptes dans des cellules saturées.
