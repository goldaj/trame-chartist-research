# D1-454 FINEROBUST

Audit, sans réentraînement, du bras fin de [D1-453](../20261208_s3r_d1_envelopeset/REPORT.md). Les cibles, le seuil et les prévisions TWIN ont été vérifiés à l'identique. Le score ponctuel **54,928 % contre 54,521 %**, soit +0,407 point, a un IC95 apparié par mois **[−1,118 ; +1,890]**. Brier 0,247619 contre 0,247736.

Sur 160 décisions changées : 85 corrections et 75 dégradations. Parmi les 983 hausses, 57 corrections et 35 dégradations ; parmi les 843 non-hausses, 28 corrections et 40 dégradations. Le gain de rappel haussier ne se maintient pas sur l'autre classe. Sans les cibles de 2017, l'écart de précision équilibrée passe de +0,407 à **+0,024 point** ; sans l'une des quatre autres années il reste entre +0,442 et +0,631 point. Ce contraste n'a pas la robustesse nécessaire pour remplacer TWIN. Ne pas sélectionner une année ou modifier le modèle sur ce résultat.

[Protocole avant audit](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/finerobust_d1.py). Deux sorties identiques. Réserve 2022–26 fermée, aucun ordre, aucun nouvel ajustement.

Commande : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/finerobust_d1.py daily454/a` après génération privée du cycle 453 ; répéter avec `daily454/b`.
