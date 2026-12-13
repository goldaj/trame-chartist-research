# H1 — Support minute complet pour préparer un CUT interne

Sur les **34 320** dates des prévisions internes OOFSEED, on retrouve **34 320 blocs de 60 minutes** avant l’origine et toutes leurs clôtures terminales concordent avec la clôture horaire à 1 point de base près. Détail : 8 016 dates en 2013, 8 760 en 2014, 8 760 en 2015 et 8 784 en 2016, aucune minute attendue absente. Les quatre archives minute vérifient taille et empreinte Git du manifeste ; l’OOF et l’horaire concordent avec leurs empreintes déjà publiées. Aucun label interne n’a été lu ici.

Ceci retire un obstacle de couverture, pas celui de l’ajustement. Les prédictions OOFSEED ne sont pas CUT : il faut encore rejouer exactement ses descripteurs sur les données antérieures requises pour chaque pli, sans réutiliser le modèle 2017–21 rétroactivement. Le contrôle ne mesure ni réception historique, ni cohérence de chaque extrême, ni performance. Les données de réserve restent fermées.

[Protocole](PROTOCOL.md) · `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python run.py` depuis la racine des données après génération de l’OOF par [OOFSEED](../20261208_s3r_exotic_oofseed/REPORT.md). Fixture de décalage d’origine vérifiée.