# GRAM · Non-fermeture causale : résultat synthétique

[Protocole](PROTOCOL.md) gelé avant exécution. `python check.py`, SHA-256 `1000af5823bd3e81db1b528b9b29c66aa1324956ebb7d774bf84021c24fd58c7`. Deux jeux déterministes de 400 trajectoires, dont 200 toujours ouvertes à l'origine. Toutes ont une cible à la même échéance. Retarder de 3 à 4 la clôture des segments encore ouverts ne modifie aucun de leurs tokens émis à t=2.

| Règle | Mécanisme : global / ouverts | Témoin à mêmes marges : global / ouverts |
|---|---:|---:|
| État ouvert seul | 50 % / 50 % | 50 % / 50 % |
| Régime seul | 50 % / 90 % | 50 % / 50 % |
| Régime × état | 90 % / 90 % | 50 % / 50 % |
| Interaction inversée | 10 % / 10 % | 50 % / 50 % |

La règle de régime qui marche sur les épisodes clos est l'opposée de celle qui marche sur les ouverts. Transférer telle quelle aux ouverts la règle observée chez les clos donne ici 10 %. Le 90 % du régime seul sur les ouverts ne vaut pas sur l'ensemble : le conditionnement compte autant que le symbole. Le témoin préserve taux de fermeture, distribution des durées et marges des cibles ; il enlève le lien entre absence de fermeture et couple régime/cible.

**Pour TRAME :** ne pas construire le vocabulaire du token ouvert en étudiant uniquement les mots ayant fini par se fermer. Si un test réel est retenu, prendre toutes les origines fixes de chaque pli, répliquer le même âge sans regarder la fermeture finale et compter séparément corrections et erreurs ajoutées. Pas de BTC, de nouvel ajustement, de score marché ni d'accès à la réserve.
