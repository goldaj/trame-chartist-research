# H1 — CUT rejoué sans voir la suite, sur 25 391 heures anciennes

Au terme de 35 plis mensuels de février 2014 à décembre 2016, le décodeur CUT d'origine, réajusté au seul passé avant chaque pli, donne **57,580 % de précision équilibrée**, Brier **0,242909**. Ce sont des prévisions internes de recherche : ce score ne remplace pas le **55,714 % CUT de 2017–21** et ne confirme pas le seuil de 60 %.

- Chaque pli apprend sur au moins 9 088 cibles admissibles, et le dernier label appris précède d’au moins 21 h le premier de son évaluation. Les 25 391 fenêtres minute sont complètes au sens du contrôle CUT. La règle DR8 de continuité et de volume retarde le premier pli de CUT par rapport à OOFSEED.
- Les **25 391 dates et cibles** rejoignent exactement OOFSEED, mais **aucun des seuils de décision enregistrés ne coïncide exactement** : les cohortes d’ajustement des deux constructions diffèrent. On ne compare pas les performances des deux banques ici, ni les désaccords sans définir préalablement un seuil commun.
- Deux agrégats identiques et même SHA-256 du contenu privé : `47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37`. La colonne CUT est vérifiée contre la fonction de suffixe officielle. Fixtures de garde exécutées, aucun marché individuel ou vecteur publié.

[Protocole](PROTOCOL.md) · Rejeu : `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python run.py sortie.npz` depuis la racine des données après OOFSEED. Le fichier de sortie reste privé. Aucun accès à 2017–21 dans ce test, ni à la réserve 2022–26.