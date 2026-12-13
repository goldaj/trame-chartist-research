# VALID : quatre grammaires distinctes ne donnent pas un arbitre fiable

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/` ; copier les scripts publiés dans un dossier de relecture, comme `trame-d1-age.py` ([mèche](../20261213_d1_wick_age_hazard_score/check.py)), `trame-d1-round.py` ([grille](../20261213_d1_round_level_phase/check.py)), `trame-d1-homometric-pool.py` ([triplet](../20261213_d1_homometric_pool/check.py)) et `trame-d1-lyndon.py` ([facteurs scellés](../20261213_d1_lyndon_sealed/check.py)). Puis `python check.py dossier` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Les empreintes des scripts, les scores agrégés, l’identité de t/y/prior/base et les deux relectures sont vérifiés.

| Grammaire (mêmes 1 826 jours) | Jours en désaccord avec TWIN | Erreurs TWIN couvertes |
|---|---:|---:|
| Mèche par âge | 80 | 34 |
| Grille ronde | 157 | 77 |
| Triplet rythmique réel | 174 | 76 |
| Lyndon scellé | 130 | 56 |
| Union | 355 | 163 |

Les quatre trajectoires de décision sont distinctes, mais les intersections deux à deux vont de 28 à 54 jours. Si on connaissait les bonnes réponses, l’union monterait à **63,403 %**. Les rotations synchronisées dans mois × signe de TWIN à recouvrement fixé donnent **63,551 %** en moyenne (quantiles 2,5–97,5 % : 62,716–64,386 %), et 1 273/2 000 égalent ou dépassent l’oracle réel. La règle « au moins deux grammaires en désaccord » change 141 décisions et fait **53,766 %** contre **54,521 %** pour TWIN. La diversité des décisions existe, mais elle ne concentre pas mieux les erreurs que le témoin. Aucune preuve d’un routeur utile ; contrôle descriptif, non confirmatoire. Aucune sortie individuelle publiée ni réserve ouverte.
