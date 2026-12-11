# H+1 · Aucun événement Bybit ne passe le précontrôle de fraîcheur

Les 10 493 lignes donnent **4 045 identifiants uniques** sur les deux fichiers. Aucun identifiant ne change de taille, côté, prix ou timestamp à sa répétition dans la journée. Le dédoublonnage change le signe de **4/40** fenêtres à t−5 min et **5/40** à t−3 h. Le délai p99 des **premières réceptions observées** reste d’environ **14 h 23** en mai et **13 h 25** en septembre. **Aucun** premier message ne remplit conjointement les deux critères figés : événement après la marge de cinq minutes du début du fichier et reçu dans les 60 s suivant son timestamp.

Ne pas tester une direction sur ces deux fichiers sous ce contrat. Ne pas en déduire que toute l’archive Bybit est inutilisable : le problème est démontré pour ces deux jours et cette publication. La relecture de préfixe confirme que la sélection causale n’est pas changée par les répétitions ultérieures. Passer à un autre canal avec présence et fraîcheur vérifiables plutôt que desserrer le seuil d’après ce résultat. Aucune cible BTC ou donnée par cas publiée.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/h1_bybit_liquidation_first_receipt.py) · [Métriques](metrics.json).
