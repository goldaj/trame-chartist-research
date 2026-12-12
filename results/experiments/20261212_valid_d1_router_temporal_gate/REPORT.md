# D1 : garde chronologique prête pour un petit pool de candidats

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Agrégats](metrics.json). **14 fixtures** : témoin valide, métadonnées manquantes, cible non quotidienne ou réservée, origine hors pli, entraînement du candidat trop tardif, feature/prédiction future, probabilité invalide, label trop tardif pour le routeur, doublon et mutation d’une future ligne. Aucun backtest déclenché.

**Deux barrières, deux questions.** Une prédiction candidate ne doit dépendre que d’entrées connues avant émission et de cibles d’ajustement connues avant le début de son pli moins 20 jours. Ensuite, même une prédiction candidate valable ne devient exemple d’ajustement du routeur que quand sa propre cible J+1 est résolue et séparée de la date de fit du routeur par son embargo de 20 jours. Les origines futures ne sont pas sélectionnées pour le préfixe courant.

Les hash ici sont vérifiés en **forme**, pas contre un manifeste signé ou instrumenté ; ils ne prouvent ni date de publication ni données d’entrée. Le prochain pilote doit comparer effectivement ces champs aux manifestes de construction, rejouer en masquant le futur, et rejeter les archives historiques incomplètes au lieu de leur fabriquer des dates. Le banc n'atteste aucun des 40 candidats anciens, ne produit aucun chiffre BTC et n'ouvre aucune réserve.
