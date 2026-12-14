# H+1 : le veto d’ordre touche peu de décisions et ne bat pas CUT

En 2021, sur 8 759 origines, 8 720 fenêtres sont complètes. Parmi 6 132 premiers passages de ±3, 1 323 reçoivent un veto (**21,58 %**), mais seuls **7** désaccords avec CUT sont effectivement annulés après entraînement long. **53,733 %** avec veto, **53,722 %** sans, **53,813 % CUT**. Gain attribuable au retrait +0,012 point, exactement la médiane du placebo (P5–95 −0,011/+0,034). Veto : 6 réparations/13 dégradations ; Q05 de l’écart à CUT −0,136 point. Brier 0,24821817 contre 0,24821837 CUT.

En 2020, 1 234 veto pour 5 988 passages et 2 décisions annulées. 56,796 % contre 56,774 % sans veto et 56,819 % CUT ; le placebo est dégénéré par manque d’origines échangeables. Avec TRAIN limité à 2020, en 2021 le veto annule 39 décisions, +0,058 point sur le bras brut, sous le placebo médian +0,080 ; 53,530 % contre 53,813 % CUT. Même support et mêmes coefficients pour le contraste brut/veto ; ne pas confondre fermeture, filtrage et décision. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py <Kraken_H1_pre_2022> <CUT_pre_2022>`. Empreintes dans le script ; agrégats seulement.