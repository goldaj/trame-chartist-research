# H+1 : le code Markov ne bat pas le témoin répétition

Sur 8 759 origines 2021, TRAIN 2017–19, **53,779 % Markov** (9 réparations, 12 dégâts) contre **53,813 % CUT** et **53,963 % répétition** (36/23 ; Q05 +0,023 point). 8 720 fenêtres complètes, 4 057 fronts ; 283 ensembles Markov/répétition strictement disjoints, 2 195 maxima Markov ambigus. Les deux codes donnent 78 décisions BTC différentes. Différence de code ≠ meilleure direction.

Le faible résultat 2021 du témoin répétition ne se répète ni en 2020 (56,784 % contre 56,819 % CUT), ni avec TRAIN limité à 2020 (53,767 % en 2021). Markov vaut 53,814 % en entraînement court (3/3 changements, Q05 −0,044 point). L’émission seule vaut 56,984 % en 2020, puis 53,570 % en 2021 ; le témoin histogramme ne gagne pas non plus. Aucun résultat de prédiction du prochain symbole revendiqué ; aucune réserve ouverte.

Rejeu `python check.py <Kraken_H1_pre_2022> <CUT_pre_2022>`, empreintes fixées et ambiguïtés conservées.