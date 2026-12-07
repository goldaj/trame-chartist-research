# D1-269 COMMONMISS — diversifier les décisions, pas revendiquer 70 %

[Protocole](../../../research/s3r_d1/PROTOCOL_269_COMMONMISS.md) · [Code](../../../research/token_grammar/commonmiss_d1.py) · [Mesures](metrics.json)

Les six sorties initiales manquent ensemble 616 des 1 826 jours (352 hausses, 264 baisses). L’union des sept sorties principales supplémentaires sauve 69 erreurs parmi ces jours (27 hausses, 42 baisses). Collectivement, elles amènent le sélecteur omniscient de **66,437 % à 70,302 %**. Ce dernier score utilise la réponse du jour pour sélectionner : **aucun modèle ne prédit à 70 %**. La règle unanime ne change plus aucun jour. Même sans dégrader une seule décision correcte de TWIN, il faudrait récupérer plus de 98 % du gain équilibré théorique disponible afin d’atteindre la cible. Mathématiquement possible sur ces vecteurs, pas une preuve de performance.

La principale contribution, QUEUEWALK, récupère 51 de ces jours, mais dégrade 136 bonnes décisions de TWIN et marque 52,774 % seul. Exemple de diversité sans qualité suffisante. Voir le détail par classe et candidat dans les mesures. Deux relectures identiques. Pas de fit ni réserve. Priorité à des décisions différentes et plus fiables, puis à un sélecteur réellement causal sur des données séparées, pas à l'utilisation de ce masque comme entrée de prédiction.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.commonmiss_d1 --out out/d1-269`.
