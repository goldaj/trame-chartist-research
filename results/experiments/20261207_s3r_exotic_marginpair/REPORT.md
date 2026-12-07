# H1-410 MARGINPAIR — la charnière ordonnée ne bat pas le Ridge

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/marginpair_h1.py) · [Agrégats](metrics.json)

Même représentation de 12 heures, quatre blocs, 12 champs. Un décodeur à charnière minimise des erreurs relatives sur des paires hausse/baisse appariées par quantile de marge CUT dans chaque classe. Il conserve le seuil par classe d'origine mais son objectif de classement ne garantit pas une bonne décision à ce seuil. Contrôle : déphaser les rangs d'une demi-classe, sans changer l'ensemble des hautes/basses sélectionnées. 337 à 2 048 paires par pli. La fixture sépare l'apprentissage par paires et par exemple et confirme que les labels hors TRAIN sont sans effet.

43 800 origines, 43 056 ajustées. Précision équilibrée : **55,266 % paires**, **55,354 % charnière individuelle**, **54,659 % paires déphasées**, **55,672 % Ridge**, **55,714 % CUT**. Face à CUT : −0,448 point (IC95 mensuel [−0,709 ; −0,196]), 1 737 décisions réparées et 1 933 dégradées. L'appariement bat son contrôle (+0,606 point [ +0,147 ; +1,061 ]) mais ne bat ni la charnière individuelle ni les repères Ridge/CUT. Brier brut de la transformation 0,246156, CUT 0,245642 ; pas de recalibration après résultat.

Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207 et 2 000 rééchantillonnages mensuels, embargo 20 h, 720 TRAIN minimum. Deux répétitions identiques, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/marginpair_h1.py exotic410/a`.
