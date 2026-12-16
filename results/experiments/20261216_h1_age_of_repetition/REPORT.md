# H+1 · L’âge d’un motif de répétition ne bat pas CUT

| Précision directionnelle équilibrée | 2020, 8 716 heures | 2021, 8 760 heures |
|---|---:|---:|
| CUT local | 56,807 % | 53,807 % |
| Phase courante seule, réapprise | 56,781 % | 53,680 % |
| Phase + âge réel, réappris | 56,748 % | 53,725 % |
| Phase + âge réel, figé | 56,691 % | 53,714 % |
| Phase actuelle + âge de la veille, réappris | 56,830 % | 53,677 % |

L’âge réel est différent de l’âge retardé sur **5 750 / 5 774** heures. Il change **43 / 38 décisions** par rapport à la phase seule. Il reste sous CUT sur les deux lots, avec 23 réparations contre 28 torts et 17 contre 24. Le témoin à âge retardé bat l’âge réel en 2020 ; l’ordre s’inverse en 2021. Aucun des intervalles mensuels des deltas d’âge réel n’exclut zéro. La Brier d’âge réel réappris est 0,244271 / 0,248251 contre 0,244268 / 0,248220 pour CUT. Ce n’est donc pas un défaut d’activation : l’âge différencie des tokens et certaines décisions, mais sans améliorer le score.

Il s’agit de l’âge **observé du motif** sur les seules bougies closes, pas de l’âge d’un régime latent identifié. Les trous et mouvements nuls interrompent le décompte ; toutes les variantes sont comparées sur le même support. Fixture et mutation des réponses après coupure réussies ; réserve inchangée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis les entrées qualifiées.
