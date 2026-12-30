# Grammaire de couture temporelle des intervalles — J+1

[Protocole](PROTOCOL.md) fixé au commit `ffed278fdb49f8ffd5cbbc2728c14363130cc575`. Au-delà de la simple connexité du graphe, la densité de recouvrement entre préfixe et suffixe peut se réduire. Les sept coupures de 8 bougies sont comparées en fractions exactes par produit croisé. MIN, POS, EDGE, JOINT des corps et du range intégral ; égalités de zone et de vote traitées explicitement. Les tableaux sont ajustés exclusivement sur CAL, sur les mêmes cibles et périodes que le parent ([composantes](../20261230_d1_interval_component_grammar/REPORT.md)).

| BTC J+1 | BA 2020–21 | Support 2020–21 | Plafond a posteriori avec support |
|---|---:|---:|---:|
| MIN corps | 48,588 % | 731/731 | 57,362 % |
| POS corps | 55,376 % | 731/731 | 57,374 % |
| EDGE corps | 50,286 % | 731/731 | 57,362 % |
| JOINT corps | 53,356 % | 527/731 | 59,081 % |
| JOINT range | 52,652 % | 707/731 | 57,966 % |
| JOINT corps retard 7 | 53,314 % | 614/731 | 58,094 % |
| JOINT corps décalage CAL 7 | 48,862 % | 584/731 | 58,848 % |

**Résultat négatif.** JOINT récent corrige 130 décisions LAST mais en dégrade 149 (classe 0, 32 R/98 D ; classe 1, 98 R/51 D). Degré de couverture 527/731, 24 cellules, 560/731 codes différents du range. Borne de gain LAST −7,739 points et COUNT −3,184. Le plafonnement fixe est réel même en utilisant les réponses : libre 59,415 %, supporté 59,081 %. POS, meilleur bras du lot récent, ne passe ni LAST ni COUNT à la borne (−4,151 et −1,193). Le renversement JOINT renomme exactement la position de la coupure : **mêmes décisions dans six fenêtres**, donc ce n'est pas un témoin indépendant d'ordre ; retard et décalage CAL restent distincts.

En 2019 seulement, JOINT a un plafond supporté 60,996 % et libre 62,757 %, mais sa BA est 49,010 %, borne −4,775 LAST. Le décalage de CAL conserve le même plafond de 60,996 % et obtient 53,151 %. Ce diagnostic n'établit pas une capacité transportable. Maximum prédictif du lot 56,236 % EDGE en 2016, positif vs LAST mais non COUNT (borne −3,719). 9/66 bornes LAST positives, aucune LAST+COUNT et aucune BA ≥60 %. Les trois plafonds supportés ≥60 sont JOINT, son renommage REV et le témoin SHIFT de la seule fenêtre 2019. Pas de promotion, pas de retune du seuil ; chercher une autre information ou une partition dont le plafond supporté dépasse effectivement 60 dans les deux fenêtres.

## Contrôles
- 486/486 BA parent reproduites ; 66 nouveaux bras (552 comptés avec les replays).
- 1 298 fixtures par fenêtre, 924 vérifications de préfixe ; invariants affine, inversion temporelle, graphe complet/vide, double comptage. Deux exécutions identiques 29,401 s et 29,784 s ; FNV-1a 64 `ddb4f350e37cb55a` du JSON agrégé complet.
- Rejouer `node run.js <CSV borné aux lignes 1–3654>` ; SHA logique FNV-1a 8bc16902c74ab2e0, dates 2012–2021. Pas de donnée brute, décision individuelle, poids ni rendement publiés. [Agrégats nouveaux](metrics.json), comparaisons locales appariées seulement, CUT/TWIN par origine non disponibles. Réserve 2022–26 fermée.
