# VALID · Changer la cible d’apprentissage ne suffit pas

Sur MONITOR 2019–21, les quatre experts peuvent être sélectionnés à **chaque origine**. On prédit soit l’erreur de la référence, soit la direction directement (avec garde de faisabilité). Dans les deux cas, on apprend sur le même WARM pré-2019, avec signature, marge et sens de la référence. Aucun changement de rythme ou de couverture imposé.

| Modèle / cible | H+1 | J+1 |
|---|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % |
| Logistique / erreur | 53,913 % | 51,223 % |
| Logistique / direction | 55,964 % | 53,620 % |
| Arbre / erreur | 53,214 % | 50,364 % |
| Arbre / direction | 55,524 % | 54,904 % |
| Oracle par origine (avec réponses) | 89,226 % | 88,211 % |

Le modèle direct logistique ne change aucune décision H+1 ; à J+1 l’arbre direct change 96 décisions, 47 réparations / 49 nuisances. L’équilibrage directionnel permet parfois moins de dégradation que l’équilibrage sur l’erreur, sans dépasser la référence. Le résultat ne permet pas de trancher la valeur de variables de régime absentes ici. Ne retenir aucun routeur. Réserve 2022–26 intacte.

Rejouer `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON` (NumPy / scikit-learn, empreintes dans le code). Aucun score par origine publié.
