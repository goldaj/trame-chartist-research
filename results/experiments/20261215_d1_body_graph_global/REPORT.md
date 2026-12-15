# J+1 · Fusionner des composantes élargit la couverture, pas la prédiction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Pont sur les deux derniers corps contre fusion d’au moins deux composantes antérieures. Les scores du [pont local](../20261214_d1_body_graph_bridge/REPORT.md) sont reproduits exactement. Les deux bras utilisent le même dernier signe ou âge, pas de nouveau champ spécifique au graphe.

| Front / modèle (BA) | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| Émissions locales / globales | 128 / 161 | 137 / 158 |
| Les deux émettent / au même front | 99 / 86 | 98 / 87 |
| TWIN | 56,696 % | **55,838 %** |
| Dernier signe local | 54,806 % | 55,253 % |
| Dernier signe global | 54,659 % | 54,727 % |
| Âge local | **56,990 %** | 54,153 % |
| Âge global | 53,568 % | 54,201 % |

62/60 émissions exclusivement globales, 29/39 exclusivement locales. Le nouveau découpage réorganise le temps, mais le dernier signe global crée 10 erreurs pour 4 réparations puis 5 pour 1 ; sa borne de gain est −3,982/−3,219 points. Le bras global accepte le raccord de composantes dont les bornes se touchent sans déjà se recouvrir, alors que le local exige un vide strict ; on ne peut pas attribuer toute la différence à la durée de mémoire seule. Aucun gain stable, pas de retouche du graphe sur ce lot.

Préfixes, fixture de connexion antérieure et UTC vérifiés ; `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
