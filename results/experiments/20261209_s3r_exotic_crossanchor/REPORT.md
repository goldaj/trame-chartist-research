# H1-877 · CROSSANCHOR

**Changer seulement la place du prix de départ réduit l’avantage apparent des cinq dernières minutes, sans le faire disparaître.** Sur **3 292 heures appariées Bitstamp–Coinbase**, les mêmes prévisions Bitstamp gelées gagnent **+2,377 points** sur la version sans les cinq dernières minutes si le départ est pris chez Bitstamp, contre **+1,178** avec le départ pris chez Coinbase, et avec la **même arrivée** dans les deux cas. Différence appariée **+1,199 point** (IC 95 % par semaines [−0,093 ; +2,430]). L’écart n’est pas établi de façon concluante.

| Label de diagnostic | CUT | CUT sans 5 minutes | Écart |
|---|---:|---:|---:|
| Départ Bitstamp, arrivée commune | 56,250 % | 53,873 % | +2,377 points |
| Départ Coinbase, même arrivée | 54,746 % | 53,569 % | +1,178 point |
| Départ commun, arrivée Bitstamp | 55,359 % | 53,267 % | +2,091 points |
| Même départ, arrivée Coinbase | 55,340 % | 53,512 % | +1,828 point |

Le contrôle qui change seulement l’arrivée donne une différence plus petite (**+0,263 point**, IC [−1,062 ; +1,492]). Avec arrivée commune, les labels diffèrent sur **317 heures (9,63 %)** ; à poids égal par heure, toutes les différences du contraste de départ sont concentrées là, par construction. Les labels natifs Bitstamp et Coinbase diffèrent sur 241 heures (7,32 %).

Comme témoin **sans apprentissage**, inverser le dernier mouvement horaire propre à chaque place donne un avantage moyen du départ de la même place de **+0,664 point** (IC [ +0,223 ; +1,392 ]), à arrivée commune. Ce témoin simple ne remplace ni CUT ni un modèle Coinbase à granularité minute. Un effet propre au prix de marquage est plausible ; le test ne permet pas de lui imputer tout l’avantage de CUT. Une arrivée « commune » est la moyenne géométrique de deux dernières cotations, pas un prix indépendant d’un troisième marché ni un milieu de carnet. Aucun seuil ni objectif n’a été changé.

[Protocole](PROTOCOL.md) prépublié (`ef53e4711eb37c3299854db3abaaa9ae202ba44c`), [code et fixtures](../../../research/token_grammar/crossanchor_h1_877.py), [table symétrique complète et empreintes](metrics.json). Deux répliques identiques des agrégats (`ccd6573e892b8e2ce53d1caf6921efb3e0dba26b7a79485785e000f9c82a64e2`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.crossanchor_h1_877 SORTIE.json`. Aucun téléchargement, prix brut, score par heure ou prévision individuelle publié ; aucun ordre, aucun ajustement, réserve 2022–26 fermée.
