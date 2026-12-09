# H1-805 TANDEMLOCK · Fermer une clause quand un motif se répète
 
Une suite comme « hausse, baisse, hausse, baisse » ferme une clause, contrairement à « hausse, hausse, baisse, baisse », malgré les mêmes fréquences. Sur **43 056 fenêtres ajustées**, 42 404 (98,48 %) ont au moins un verrou et le dernier verrou diffère du témoin à copie tournée dans **32 017 fenêtres (74,36 %)**. La première tranche de 744 heures conserve CUT faute d’historique d’ajustement, sans être retirée de la mesure. L'assertion de développement supposait à tort un ajustement sur toutes les origines ; elle a été remplacée par une vérification de couverture et le repli prévu a été conservé, sans changer l’estimateur.
 
| Lecture | Exactitude équilibrée sur 43 800 h | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Tandem | 55,624 % | 0,245645 | 193 / 234 |
| Coupe fixe | 55,640 % | 0,245650 | 122 / 155 |
| Copie tournée | 55,606 % | 0,245654 | 129 / 177 |
 
L’écart tandem–fixe vaut −0,015 point, IC95 % par mois −0,128 à +0,088. Les frontières changent sans mieux prédire. Âge moyen depuis le dernier verrou **2,49 heures**, en comptant les fenêtres non fermées avec âge égal à 16.
 
**Variante or, même règle et même cible BTC/USD.** En gardant la seule intersection PAXG, **4 008 coupes sur 10 041 (39,92 %)** changent. **54,207 %** en BTC/PAXG contre **54,156 %** en BTC/USDT : **+0,051 point** (IC95 % −0,287 à +0,389), sous **CUT 54,276 %**. Le Brier est aussi légèrement moins bon que la version USDT. Les limites et empreintes des mêmes fichiers que [H1-803](../20261209_s3r_exotic_goldnumeraire/REPORT.md) sont dans les métriques. Aucune cotation d'or inventée avant le listing. Réserve fermée ; aucun ordre. Deux sorties métriques et deux archives privées identiques octet pour octet.
 
[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/tandemlock_h1_805.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tandemlock_h1_805.py tandem805/a`.
