# Cycle 33 · SUFFIX : savoir lire des mots de quatre ou huit bougies

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/793accc8c2e24cf5139b055e259c6331bf93ab98/research/s3r_exotic/PROTOCOL_33_SUFFIX.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un alphabet de neuf lettres combine rang de clôture et amplitude relative. Les mots sont décomptés uniquement sur TRAIN, avec retour progressif aux suffixes plus courts. Le témoin préserve la lettre finale mais trie le passé. Les scores sont ceux de la **direction du prochain mouvement**, pas du prochain token.

| Année | Ancre | L4 seul | L1 + ancre | L4 + ancre | Sac L4 + ancre | L8 + ancre | Sac L8 + ancre |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 52,97 % | 53,67 % | 53,13 % | 53,29 % | 53,41 % | 53,33 % |
| 2018 | 56,66 % | 54,39 % | 56,44 % | 56,61 % | 56,28 % | 56,53 % | 56,24 % |
| 2019 | 55,60 % | 54,90 % | 55,51 % | 55,58 % | 55,83 % | 55,43 % | 55,68 % |
| 2020 | 56,00 % | 53,69 % | 55,69 % | 54,63 % | 55,03 % | 54,61 % | 54,80 % |
| 2021 | 53,63 % | 53,10 % | 53,48 % | 53,30 % | 53,43 % | 53,33 % | 53,12 % |
| Regroupé | 55,01 % | 53,76 % | 54,89 % | 54,59 % | 54,71 % | 54,60 % | 54,57 % |

**Résultat négatif.** L4 primaire fait −0,42 pp contre l'ancre (IC95 apparié [−0,69 ; −0,13]) et −0,30 pp contre L1 (IC [−0,57 ; −0,03]). Il fait −0,12 pp face au témoin sans ordre (IC [−0,32 ; +0,08]), qu'il ne bat qu'une année. Pour un mot ordonné à huit lettres, seuls 469 des 43 800 contextes réapparaissent dans le TRAIN correspondant (1,07 %) ; les sacs L8 réapparaissent sur 50,52 % des cas. La sparsité pousse le modèle ordonné à raccourcir son contexte, sans score supérieur ici.

Tests : intervention future, trou horaire, permutation du préfixe, posterior analytique et mot inconnu, parité avec l'ancre de CHORUS, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.suffix --out exotic33`. [Métriques et provenance](metrics.json). Pas de données par cas publiées, aucune réserve ouverte, aucun 60 % atteint ou confirmé.

**Suite :** factoriser la syntaxe par transitions courtes partagées au lieu de compter des mots entiers, à budget comparable à l'ancre. Séparer explicitement la prédiction du prochain caractère et celle du prochain mouvement.
