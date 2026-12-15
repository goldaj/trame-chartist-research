# WORLD · GLD : choisir une époque qui « ressemble » au présent n'aide pas

À taille d'apprentissage égale (504 séances), rapprocher volatilité, tendance normalisée et autocorrélation ne permet pas de retrouver de manière fiable le meilleur historique. Sur **2 516 séances**, le choix par régime donne **48,56 %**, contre **50,30 %** pour les données récentes et **50,92 %** pour la fenêtre la plus récente parmi les fenêtres anciennes autorisées. Ce dernier contraste isole le choix par ressemblance, plutôt que le simple fait de remonter dans le passé.

| Méthode de choix | 2012–2018 (1 760) | 2019–2021 (756) | Ensemble (2 516) |
|---|---:|---:|---:|
| 504 derniers cas | 50,20 % | 50,10 % | 50,30 % |
| Analogue ancien selon le régime | 50,12 % | 45,52 % | 48,56 % |
| Fenêtre ancienne la plus récente autorisée | 51,47 % | 48,76 % | 50,92 % |
| Tout le passé disponible | 51,40 % | 50,06 % | 50,79 % |

L'analogue choisit une autre fenêtre 39 trimestres sur 40. Il produit 1 082 choix différents du récent, mais pas des choix plus justes : écart global **−1,74 point** face au récent (IC95 % par mois −4,14/+0,58) et **−2,36 points** face au témoin ancien (−4,59/−0,18). Il a un Brier plus mauvais que celui du récent mais meilleur que celui du témoin ancien. L'expérience ne remet pas en cause le [constat à durée égale](../20261215_world_gld_equal_duration/REPORT.md) que certaines périodes sont meilleures ; elle réfute l'intérêt pratique de cette règle de proximité précise sur ces données. Ne pas chercher de nouveaux seuils sur ce même lot.

Produit GLD et non or spot. Trimestres gelés avant les cibles, même logistique que le premier pilote, cible prochaine séance, données d'émetteur épinglées. Modifier les futures valeurs et les futures étiquettes ne change pas la fenêtre et les décisions du trimestre témoin. Aucune valeur réservée lue. Rejeu `python check.py <archive XLSX> <check.py du premier pilote>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).