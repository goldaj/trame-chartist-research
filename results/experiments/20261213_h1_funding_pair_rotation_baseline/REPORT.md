# H+1 · L’écart de funding BTC–ETH ne bat pas le calendrier seul

Avec les heures de calcul conservées à la milliseconde et une garde d’une heure pleine, le niveau commun et l’écart de funding BTC−ETH donnent **53,540 %**, contre **53,813 % CUT** sur **8 759 heures communes de 2021**. Le candidat corrige 210 décisions et en dégrade 235. Écart −0,273 point, IC mensuel **[−0,704 ; +0,145]** : pas de gain établi.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| CUT | 53,813 % | 0,248218 |
| Calendrier et âge seuls | 53,628 % | 0,248166 |
| + taux BTC seul | 53,596 % | 0,248190 |
| + niveau commun et écart relatif actuel | 53,540 % | 0,248198 |
| + niveau commun et écart d’un règlement plus ancien | 53,608 % | 0,248165 |

Le vrai écart ne bat ni la politique purement horaire ni sa version retardée, même si sa perte probabiliste est un peu plus faible que CUT. Ce résultat ne teste pas l'arrondi comme un bras prédictif et n'invalide pas un éventuel flux indépendant sur une autre plateforme. Le dernier taux du jour n’est jamais anticipé : la grille exige que les deux calculs et toute la garde soient écoulés. Heure de première réception non attestée.

8 730 heures TRAIN 2020, embargo 20 heures, deux replays identiques et 48 archives SHA vérifiées. Cible originelle BTC/USD Bitstamp ; aucun résultat individuel, prix, ordre ou réserve ouverte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>` depuis le checkout historique.
