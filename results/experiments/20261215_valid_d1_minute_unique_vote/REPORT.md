# VALID — Les corrections propres au vote minute ne dépassent pas le hasard apparié
Le menu de départ est TWIN, déplacement seul et vote horaire. L’oracle connaît les réponses ; on ajoute uniquement les décisions opposées au menu entier que le vote minute permet. Aucun score du parent n’est réajusté.

| Lot | Désaccords propres | Réparations | Gain oracle | P95 du placebo | Placebos au moins aussi bons |
|---|---:|---:|---:|---:|---:|
| 2020 | 11 | 5 | +1,442 pt | +2,087 pts | 47,4 % |
| 2021 | 33 | 15 | +4,065 pts | +4,373 pts | 32,7 % |

En 2021 le +4,065 points pourrait sembler un apport fort, mais en choisissant **les réponses rétrospectivement**, près d’un tiers des activations aléatoires de même taille et de mêmes mois, marges et côtés font au moins autant. C’est une mesure de diversité rétrospective, pas un score de prévision. Le modèle causal minute reste à 51,417 % cette année contre TWIN 55,698 %. Le résultat concerne ce token et ce comparatif précis, pas la granularité minute en général.

4 096 témoins par année, graine et épingles dans le code. Rejeu un fil sous verrou VALID : `PYTHONPATH=. python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Parent J+1](../20261215_d1_minute_ordinal_displacement_conflict/REPORT.md). Réserve fermée.
