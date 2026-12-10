# VALID — sensibilité de la dominance à la résolution de prix

Même 43 800 origines H+1. Même horizon et aucun réentraînement. Nombre de changements (fermetures perdues, ajoutées ou déplacées), par rapport au découpage non arrondi :

| Arrondi des corps | Signes actifs gardés à l'identique | Arrondi avant le seuil de 10 pb |
|---|---:|---:|
| 1 pb | 2 542 (5,80 %) | 4 138 (9,45 %) |
| 2,5 pb | 5 039 (11,50 %) | 7 949 (18,15 %) |
| 5 pb | 8 082 (18,45 %) | 12 499 (28,54 %) |

Même avec le même alphabet, les comparaisons d'amplitudes se transforment en ex æquo ; au pas de 1 pb, 1 533 anciennes clôtures disparaissent et 604 sont déplacées. Le retour des seuls signes est exactement stable tant que ces signes ne changent pas. Une grammaire qui compare les tailles au point de base doit donc signaler les égalités plutôt que traiter le rang comme robuste à la précision d'entrée. Ce test n'établit ni l'erreur réelle des sources ni une baisse de précision directionnelle.

Source et horaire épinglés, deux exécutions identiques, aucun accès réserve. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_dominance_resolution.py`.
