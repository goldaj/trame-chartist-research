# D1-705 EDITWEIGHT · Pondérer l'apprentissage par la nouveauté lexicale

**Aucun gain.** À grammaire et décodeur fixes, privilégier les exemples dont le mot diffère des sept jours précédents atteint **53,410 %** de précision équilibrée. Même décodeur, poids uniformes : **53,402 %**. Mêmes poids, décalés du bon exemple en apprentissage : **53,613 %**. TWIN : **54,521 %**.

| Variante | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Nouveauté réelle | 53,410 % | 0,247837 | 102 / 124 |
| Décalage de 31 exemples TRAIN | 53,613 % | 0,247810 | 106 / 124 |
| Poids uniformes | 53,402 % | 0,247731 | 105 / 127 |

Les mots sont disponibles sur les 1 826 jours ; 1 706 prévisions peuvent être ajustées après le minimum d'apprentissage et l'embargo, les autres gardent TWIN. La distance médiane au plus proche des sept derniers mots est de 3 champs sur 8. L'échantillon effectif pondéré représente 95,9–96,8 % des effectifs d'apprentissage. Le contraste est donc modeste mais déplace 40 directions par rapport aux poids uniformes. Le gain de 0,008 point contre ce témoin a un IC95 % par blocs mensuels de −0,694 à +0,738 point ; l'IC contre TWIN est de −2,795 à +0,591 points. Aucune conclusion sur une règle de poids plus agressive ; ne pas la choisir après ces résultats.

Mécanisme : quatre tranches de six heures, déplacement net rapporté à la somme des corps absolus (borné à ±1), quote-part des mèches dans l'amplitude, quantification de chaque paire sur trois et deux niveaux. La pondération ne change que les résidus d'entraînement, sans redécouper les mots ni filtrer les origines. Témoins du cas synthétique et de l'invariance de préfixe, poids unitaires équivalents au Ridge de référence à 10⁻¹³ près. Validation mensuelle après embargo de 20 jours ; lot 2017–21 exploratoire, réserve 2022–26 fermée.

[Protocole gelé](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/editweight_d1_705.py). Depuis la racine, `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/editweight_d1_705.py daily705/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.
