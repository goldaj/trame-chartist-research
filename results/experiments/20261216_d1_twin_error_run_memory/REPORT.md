# D1 — Les séries d’erreurs récentes ne rendent pas TWIN plus fiable

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Inertie du côté prévu, sans étiquette d’erreur | 54,908 % | 54,774 % |
| Longueur de la suite récente d’erreurs | 55,573 % | 53,985 % |
| Même suite lue à rebours | 52,669 % | 52,702 % |
| Compte total des erreurs, sans ordre | 53,854 % | 54,960 % |

La vraie suite d’erreurs est meilleure que son miroir, mais reste en dessous de TWIN et n’est pas meilleure que le compte simple les deux ans. Elle répare/dégrade **32/38** décisions en 2020, **33/39** en 2021. Brier 0,244038 / 0,251516 contre 0,243257 / 0,249911. L’ordre modifie le token sur **222 / 195** jours. Il encode quelque chose, sans fournir de direction qui se reproduise.

Les quatre vérités antérieures sont connues à l’origine du test. Inverser les réponses futures n’a pas changé les tokens disponibles avant elles. Marqueur UTC passé, 366/365 jours, paramètres stables, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
