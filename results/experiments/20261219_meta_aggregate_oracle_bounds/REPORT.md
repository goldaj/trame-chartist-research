# J+1 : trois experts peuvent se compléter, sans dire quand les choisir
[Protocole](PROTOCOL.md) · [Agrégats d'entrée](../20261219_d1_native_training_duration/aggregate.json) · `node bounds.js CHEMIN_AGREGATS.json`. À partir des seuls comptes publics de TWIN, du fit récent et du combiné, on retrouve les bonnes réponses par classe. Les intersections deux à deux sont connues sur chaque lot mais pas leur répartition. Énumérer tous les tableaux entiers compatibles permet de borner l'union des bonnes réponses, l'oracle qui choisit après coup un expert juste dès qu’il en reste un.

| Agrégat utilisé séparément | Jours | BA de cet oracle, min à max | Cas où les trois se trompent ensemble |
|---|---:|---:|---:|
| 2020 | 366 | 77,12 % à 88,63 % | 48 à 81 |
| 2021 | 365 | 67,73 % à 75,04 % | 92 à 117 |
| Total | 731 | 72,08 % à 82,02 % | 140 à 198 |

Les extrêmes sont réalisables dans le modèle des agrégats de chaque ligne ; les intervalles sont **des bornes combinatoires, pas des intervalles de confiance**. La ligne totale utilise les seuls agrégats poolés et n'impose pas les contraintes des lignes annuelles ; les deux extrêmes d'une ligne ne décrivent pas forcément le même tableau. Le pire oracle compatible en 2021 reste au-dessus de 60 %, alors qu'aucun mélange fixe ne conserve les gains des deux années. Ce que l’on ne sait toujours pas est de reconnaître **avant** la clôture les jours où chacun a raison. Une part des erreurs est commune même à cet oracle.

Deux cas synthétiques et deux sorties identiques. Aucun fit, prédiction individuelle, décision de promotion ou lecture de réserve.
