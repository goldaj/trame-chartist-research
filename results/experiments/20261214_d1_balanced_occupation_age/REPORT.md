# L’âge des fermetures équilibrées ne bat pas TWIN à J+1

Sur **364 origines 2021**, 336 ont 14 jours contigus (351 origines TRAIN 2020). L’âge du dernier retour équilibré fait **53,615 %** contre **55,838 % TWIN**, 30 réparations pour 38 dégradations, borne basse du delta **−5,253 points**. Le retour après visite des deux côtés fait 53,138 % et le retour simple 49,719 %. La variante stricte est la moins mauvaise, pas un progrès ; son léger gain de Brier n’améliore pas la direction.

Le compteur de temps est plafonné à 14 jours sur 92 des 336 origines du bras strict, contre 3 et 0 pour les témoins. Le seuil lexical élimine donc beaucoup d’occasions, sans signal transférable constaté. Le prévol rejetait la *lettre d’aire* faute de résidu ; ce test séparé rejette l’augmentation fondée sur son *calendrier* dans ce lot, sans changer l’étude initiale.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Inputs vérifiés, pas de signal à travers les trous ni d’accès aux réserves.