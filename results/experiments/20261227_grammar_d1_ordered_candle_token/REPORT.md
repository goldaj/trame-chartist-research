# Prochain token de bougie cohérente relativement à la clôture actuelle

Protocole préalable [0a8967e](https://github.com/goldaj/trame-chartist-research/commit/0a8967e2dda03956edc3c3ff40e93cc7375a295a). 42 ajustements six fenêtres, trois signes ordonnés (bas, clôture, haut) relatifs à la clôture précédente, 10 états possibles sur27. Fixtures ordre, égalités, normalisation et support : PASS, deux rejeux identiques. Cible direction = signe strict de clôture suivant ; un token complet comprend plus d'information, mais l'objectif de direction est inchangé.

| Fenêtre | Bras | Top1 token % | NLL | Masse impossible % | BA direction % | LAST BA % | Borne basse Δ LAST pp |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015–2015 | PRODUCT-ROOT | 50.411 | 0.98598 | 5.752 | 50.000 | 44.059 | 1.780 |
| 2015–2015 | MASK-ROOT | 50.411 | 0.92674 | 0.000 | 50.000 | 44.059 | 1.780 |
| 2015–2015 | JOINT-ROOT | 50.411 | 0.95392 | 0.000 | 50.000 | 44.059 | 1.780 |
| 2015–2015 | PRODUCT-CURRENT | 50.137 | 0.94483 | 5.348 | 44.042 | 44.059 | -0.263 |
| 2015–2015 | MASK-CURRENT | 50.137 | 0.88848 | 0.000 | 44.042 | 44.059 | -0.263 |
| 2015–2015 | JOINT-CURRENT | 50.137 | 0.91855 | 0.000 | 44.341 | 44.059 | 0.000 |
| 2016–2016 | PRODUCT-ROOT | 56.557 | 0.94831 | 4.833 | 50.000 | 53.068 | -7.024 |
| 2016–2016 | MASK-ROOT | 56.557 | 0.89877 | 0.000 | 50.000 | 53.068 | -7.024 |
| 2016–2016 | JOINT-ROOT | 56.557 | 0.91531 | 0.000 | 50.000 | 53.068 | -7.024 |
| 2016–2016 | PRODUCT-CURRENT | 56.011 | 0.94502 | 4.222 | 52.830 | 53.068 | -1.353 |
| 2016–2016 | MASK-CURRENT | 56.011 | 0.90161 | 0.000 | 52.830 | 53.068 | -1.353 |
| 2016–2016 | JOINT-CURRENT | 56.011 | 0.92027 | 0.000 | 50.156 | 53.068 | -7.055 |
| 2017–2017 | PRODUCT-ROOT | 58.082 | 0.89376 | 4.280 | 50.000 | 46.597 | 0.096 |
| 2017–2017 | MASK-ROOT | 58.082 | 0.85002 | 0.000 | 50.000 | 46.597 | 0.096 |
| 2017–2017 | JOINT-ROOT | 58.082 | 0.87188 | 0.000 | 50.000 | 46.597 | 0.096 |
| 2017–2017 | PRODUCT-CURRENT | 58.356 | 0.88792 | 3.850 | 47.733 | 46.597 | 0.239 |
| 2017–2017 | MASK-CURRENT | 58.356 | 0.84798 | 0.000 | 47.733 | 46.597 | 0.239 |
| 2017–2017 | JOINT-CURRENT | 58.082 | 0.86808 | 0.000 | 47.272 | 46.597 | -0.457 |
| 2018–2018 | PRODUCT-ROOT | 47.671 | 0.94030 | 3.782 | 50.000 | 55.632 | -8.650 |
| 2018–2018 | MASK-ROOT | 47.671 | 0.90174 | 0.000 | 50.000 | 55.632 | -8.650 |
| 2018–2018 | JOINT-ROOT | 47.671 | 0.91533 | 0.000 | 50.000 | 55.632 | -8.650 |
| 2018–2018 | PRODUCT-CURRENT | 48.767 | 0.92738 | 3.438 | 55.342 | 55.632 | -1.397 |
| 2018–2018 | MASK-CURRENT | 48.767 | 0.89200 | 0.000 | 55.342 | 55.632 | -1.397 |
| 2018–2018 | JOINT-CURRENT | 48.767 | 0.90750 | 0.000 | 50.569 | 55.632 | -8.467 |
| 2019–2019 | PRODUCT-ROOT | 50.411 | 0.92404 | 3.481 | 50.000 | 51.005 | -6.154 |
| 2019–2019 | MASK-ROOT | 50.411 | 0.88861 | 0.000 | 50.000 | 51.005 | -6.154 |
| 2019–2019 | JOINT-ROOT | 50.411 | 0.89969 | 0.000 | 50.000 | 51.005 | -6.154 |
| 2019–2019 | PRODUCT-CURRENT | 50.685 | 0.92000 | 3.062 | 51.005 | 51.005 | -0.571 |
| 2019–2019 | MASK-CURRENT | 50.685 | 0.88877 | 0.000 | 51.005 | 51.005 | -0.571 |
| 2019–2019 | JOINT-CURRENT | 50.685 | 0.90014 | 0.000 | 51.005 | 51.005 | -0.571 |
| 2020–2021 | PRODUCT-ROOT | 53.625 | 0.81431 | 3.240 | 50.000 | 57.362 | -10.506 |
| 2020–2021 | MASK-ROOT | 53.625 | 0.78137 | 0.000 | 50.000 | 57.362 | -10.506 |
| 2020–2021 | JOINT-ROOT | 53.625 | 0.80490 | 0.000 | 50.000 | 57.362 | -10.506 |
| 2020–2021 | PRODUCT-CURRENT | 53.352 | 0.80521 | 2.775 | 57.212 | 57.362 | -0.585 |
| 2020–2021 | MASK-CURRENT | 53.352 | 0.77700 | 0.000 | 57.212 | 57.362 | -0.585 |
| 2020–2021 | JOINT-CURRENT | 53.352 | 0.79968 | 0.000 | 57.212 | 57.362 | -0.585 |

2020/21 : modèle conditionnel au token courant PRODUCT-CURRENT perd 2,775 % de masse sur états impossibles, MASK-CURRENT la ramène à zéro et améliore NLL0,80521→0,77700. Le top1 reste53,352 % ; MASK-ROOT statique53,625 % et NLL0,78137, proche du conditionnel. Les trois modèles conditionnels donnent la même BA57,212 % et la même borne−0,585 pp contre LAST57,362. L'ajout d'une représentation de la bougie entière et du masque de cohérence ne crée pas de gain directionnel. Ici aucun top1 produit n'est illégal, contrairement au token de classement multi-actifs ; la correction concerne la distribution. Top1 joint élevé par rapport aux 10 états possibles ne prouve pas précision supérieure en direction ; c'est un autre objectif. 

Le découpage est déterministe sans inventer l'ordre du haut et du bas à l'intérieur de la bougie. Pas de nouveau seuil, TWIN non apparié, réserve fermée, aucun 60 % directionnel confirmé. Reproduction `node runner.js <CSV borné>`. Aucune prévision individuelle ni prix publiés.
