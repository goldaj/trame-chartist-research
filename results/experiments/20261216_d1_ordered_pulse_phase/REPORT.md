# J+1 · Deux impulsions distinguent des journées, sans mieux prédire les deux années

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Signes des deux décalages ordonnés | 54,93 % | 56,27 % |
| Mêmes signes non ordonnés | 55,16 % | 55,98 % |
| Signe de l’écart moyen des deux pics | 56,50 % | 56,53 % |
| Ordre après translation des volumes de huit heures | 56,78 % | 55,05 % |

Les deux pics réels de chaque canal ont des centres égaux sur 54 puis 39 jours ; parmi eux, **11 puis 12** cachent une avance et un retard opposés. C’est une occurrence réelle du mécanisme [isolé en simulation](../20261216_gram_centroid_pulse_alias/REPORT.md), sans implication causale entre le volume et l’amplitude.

Le token ordonné fait **7 corrections pour 15 torts** en 2020, puis **8 pour 6** en 2021. Son gain 2021 (+0,575 point) reste compatible avec zéro (−0,60 à +1,94). Le meilleur score en 2021 vient du signe de l’écart moyen, seulement **trois corrections et aucun tort**, sans gain en 2020. L’ordre ne bat ni cette règle ni son témoin sur deux lots. L’ordre et sa rotation partagent la même capacité du décodeur ; les signatures plus courtes n’occupent pas toutes les cases.

Précontrôle UTC et mutation des réponses futures passés. La réserve n’est pas ouverte. [Protocole](PROTOCOL.md) · [Calcul](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_volume_centroid/REPORT.md).
