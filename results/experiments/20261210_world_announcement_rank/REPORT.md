# WORLD · Rang vrai du token aux annonces, macro parfaite

Dans les 17 cas par horizon, **chacun des trois blocs marché place toujours sa propre vérité dans son top 20**. Avec M2 et CPI fixés aux vraies valeurs, le passage au jeton complet en filtre pourtant 14 à H+1 et 15 à J+1.

| Verdict token complet | H+1 | J+1 |
|---|---:|---:|
| Dans les 20 propositions | 3 | 2 |
| Un lecteur de marché seul hors des 20 | 0 | 0 |
| Le produit des rangs marginaux dépasse déjà 20 | 8 | 7 |
| Produit ≤20, mais d’autres combinaisons passent devant | 6 | 8 |
| Vrai résultat sans masse | 0 | 0 |

Rang conjoint médian : 117 à H+1, 55 à J+1. Le produit des rangs est une borne basse, pas le rang lui-même. Regarder seulement les top 20 des blocs passe à côté d’un problème de classement de leurs combinaisons. La piste pour l’étape suivante est d’examiner si un classement conjoint mieux structuré réordonne utilement les tokens, et non de privilégier arbitrairement un bloc ou d'ajouter un flux à partir de ces 17 cas. Un échec du produit ne prouve pas qu’une dépendance apprenable existe ; les annonces peuvent recouper les mêmes événements d’un horizon à l’autre.

Classement cartésien exact et ordre des ex æquo testés, accord avec le décodeur top 20 préexistant, deux sorties identiques. Prévisions gelées, oracles rétrospectifs non déployables, aucune direction BTC ni donnée par annonce publiée. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_announcement_rank.py experiments-local/worldhour928/first/private.npz experiments-local/worldtoken839/first/private.npz`.
