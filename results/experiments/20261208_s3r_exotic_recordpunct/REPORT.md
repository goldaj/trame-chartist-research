# H1-547 RECORDPUNCT — résultat exploratoire

Une bougie ferme le fragment lorsqu’elle établit deux records à la fois (plage et efficacité du corps), avec une limite de huit heures. Le mot diffère du découpage fixe dans **38 211/43 056 fenêtres (88,7 %)** ; 10 530 portent une fermeture par record comme dernière frontière connue, 37 213 comportent en outre un fragment ouvert. Les frontières sont émises dès connaissance, non révisées.

**55,704 %** contre **55,714 % coupe fixe**, **55,652 % témoin de la veille**, **55,678 % marges** et **55,714 % CUT**. 438 décisions changent face à la coupe fixe. Candidat − CUT : −0,010 point, IC95 [−0,115 ; +0,093]. Brier 0,245631 contre 0,245589 en coupe fixe et 0,245642 CUT ; aucun gain établi. Les deux schémas comparent de vraies différences entre mots, pas seulement la présence de nouveaux champs.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/recordpunct_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/recordpunct_h1.py exotic547/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `c6b57bf843811e894a5948e0f36e910073075386f87e06ddd9bba795888f9989`. Aucun ordre.
