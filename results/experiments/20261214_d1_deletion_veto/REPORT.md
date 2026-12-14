# J+1 : le veto d’ordre ne transfère pas

2021, 364 jours : TWIN **55,838 %**, barrière brute **54,494 %**, barrière filtrée **54,213 %**. Sur 361 fenêtres complètes, 341 passages, 140 veto et **17** annulations effectives. Le veto supprime 9 réparations et 8 dégâts ; effet **−0,281 point**, exactement la médiane des annulations témoins, P5–95 −0,831 à +0,819. Q05 du filtré contre TWIN −3,040 points. Le Brier recule (0,249701 contre 0,249992), mais la direction à seuil gelé se dégrade.

2020, 366 jours : 56,696 % TWIN, 53,568 % brut, 53,657 % filtré. +0,089 point, médiane du témoin. TRAIN 2020 seul → 2021 : 50,610 % brut, 52,259 % filtré, gain de +1,649 points inférieur à la médiane du témoin +2,749. Rien à promouvoir. Au même coefficient et sur les mêmes fenêtres, le veto n’a pas donné de ciblage transférable. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py <Kraken_H1_pre_2022> <TWIN_pre_2022>`. Empreintes contrôlées dans le script.