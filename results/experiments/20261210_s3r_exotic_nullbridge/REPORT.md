# H1-972 · NULL-BRIDGE : attendre la sortie du neutre ne bat pas CUT

Sur **8 488 heures appariées** BTC/USD et ETH/BTC de 2021, l’association réapparaît en signe opposé après une suite d’états neutres dans **2 182** fenêtres. La précision équilibrée est **53,638 %** contre **53,744 %** pour CUT (−0,106 point, IC par mois [−0,232 ; +0,034]). Les témoins font 53,612 % pour le changement direct, 53,637 % lors d’une sortie neutre de même signe, 53,696 % sans frontière, 53,756 % avec ETH/BTC retardé de 24 h. La version primaire change 41 décisions et améliore à peine le Brier (0,248181 vs 0,248190).

L’état neutre ici veut dire « déterminant exactement nul », et non « rendements nuls », qui sont ignorés. Sur la fixture exhaustive de mots de sept événements, les trois cas apparaissent et la première fermeture déjà observée résiste à la troncature du futur. Les codes retiennent le rang d’événement, la durée de neutralité mesurée en événements, les signes et le déterminant normalisé. Les replays privés concordent octet par octet ; TRAIN = 8 402 heures avec embargo. La cible, la référence et le support ne changent pas. Le budget, les sources et les paramètres sont épinglés ; réserve fermée. Aucun gain établi.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/nullbridge_h1_972.py /tmp/nullbridge972`.
