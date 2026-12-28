# Union des opportunités de dominance grossière multi-actifs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/760e4b982a581a05fb52d222f5f5855d11bef161) · [Code](run.py) · [Agrégats](metrics.json) · [Étude d'origine](../../../results/experiments/20261228_world_d1_peer_dominance_tie_context/REPORT.md)

**Résultat intéressant, non confirmé :** le témoin causal d'unanimité des deux variantes grossières franchit ponctuellement 60 % BA sur BTC 2020–21 : **60,524 %**, contre COUNT 59,011 %, soit +1,514 pp. Cependant la borne inférieure descriptive de la différence est −0,163 pp ; aucune confirmation indépendante à 60 %. Les mêmes règles en 2019 donnent 52,102 % contre 51,968 %, et la borne est négative. Ne pas promouvoir, ne pas sélectionner un seuil sur ces dates.

## Résultats appariés

| Actif | DEV | COUNT | OWN | PEER | Unanimité | Borne Δ vs COUNT (pp) | Union causale | Oracle union | Corrections parfaites minimum pour BA 60 % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,968 | 53,848 | 46,401 | 52,102 | -1,893 | 48,147 | 70,633 | 30 |
| BTC | 2020–21 | 59,011 | 59,274 | 59,415 | 60,524 | -0,163 | 58,165 | 75,569 | 7 |
| ETH | 2019 | 53,396 | 55,354 | 56,519 | 55,922 | -0,213 | 55,951 | 69,717 | 24 |
| ETH | 2020–21 | 55,506 | 56,640 | 55,451 | 56,612 | -0,399 | 55,479 | 73,442 | 30 |
| XRP | 2019 | 56,689 | 59,480 | 54,133 | 57,941 | -1,138 | 55,671 | 71,923 | 12 |
| XRP | 2020–21 | 57,029 | 54,870 | 54,300 | 56,342 | -1,907 | 52,829 | 68,091 | 21 |
| LTC | 2019 | 54,332 | 54,692 | 53,303 | 54,392 | -1,659 | 53,604 | 72,875 | 21 |
| LTC | 2020–21 | 51,533 | 52,449 | 51,581 | 51,663 | -1,714 | 52,367 | 66,000 | 62 |

Les colonnes sont des pourcentages BA sauf le nombre final et la borne en points. L'oracle connaît la vraie réponse, donc ne constitue pas un modèle prédictif. 2019 : 330 TRAIN et 365 DEV ; 2020–21 : 695 TRAIN et 731 DEV. COUNT/OWN/PEER reproduisent exactement les 24 BA correspondantes du pilote d'origine (écart nul sur les huit fenêtres et les trois bras). L'union causale, au contraire de l'unanimité, applique tous les désaccords.

## Diagnostic BTC 2020–21

| Groupe causal | Occurrences | Erreurs COUNT corrigibles (R) | Réponses COUNT correctes sacrifiées (H) | Résultat R/H |
|---|---:|---:|---:|---|
| Les deux | 46 | 30 | 16 | +14 réponses brutes |
| OWN seulement | 58 | 25 | 33 | −8 |
| PEER seulement | 148 | 69 | 79 | −10 |
| Union | 252 | 124 | 128 | −4 |
| Aucun | 479 | 181 erreurs non couvertes | 298 correctes conservées | 0 modification |

Le chevauchement est limité : 30 réparations communes, 25 propres à OWN, 69 propres à PEER. L'union des opportunités donne un plafond 75,569 % BA (contre 66,190 % et 72,208 % séparément), mais appliquer tout dégrade à 58,165 %. Il suffirait descriptivement de sept corrections parfaites parmi les 124, sous choix a posteriori des plus grands poids de classe. L'unanimité applique réellement 46 modifications et gagne 14 réponses brutes ; classe 0 : 2 réparations, 12 dégradations ; classe 1 : 28 réparations, 4 dégradations. Cet effet fortement asymétrique doit être séparé d'un détecteur d'erreurs véritablement transférable. Il n'est pas établi au-delà de ces fenêtres déjà explorées. Toutes les bornes comparatives d'unanimité restent négatives. Le même groupe en 2019 a 13 R / 12 H seulement ; la direction de l'effet est plus faible. La colonne « repairs_by_class » du groupe NEITHER dans JSON désigne uniquement les erreurs COUNT non couvertes, pas des réparations possibles ; « harms_by_class » les bonnes réponses conservées.

## Reproductibilité et limites

16 807 fixtures synthétiques (6 000 différences robuste/grossière), mêmes 16 SHA d'archives Bitstamp, tests de partition et deux sorties identiques SHA-256 `e0d883be97b8d179733a92fa7ea9d3185909975eb861c9e42538ac92b186f1ec`. Le code reçoit les six chemins des archives utilisées par l'étude d'origine. Les prix et prédictions par date ne sont pas publiés. Deux compositions causales × 8 fenêtres = 16 évaluations nouvelles, plus 96 ajustements rejoués du pilote initial, pas 112 grammaires. Aucun test de réserve 2022–26 ni gain confirmé. Priorité scientifique : diagnostic de stabilité à classe et support comparables, sans choisir le meilleur résultat DEV ni affiner sur ces mêmes dates.
