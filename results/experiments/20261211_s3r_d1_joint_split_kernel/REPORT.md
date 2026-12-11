# D1-1223 · Plus de fréquences aident un peu le décodeur, pas le score final

Sur **1 826 jours**, traitement identique de la grammaire LZ jointe/séparée : **52,478 %** modèle linéaire, **52,665 %** à 32 fréquences (primaire), **53,326 %** à 128, **54,521 % TWIN**. Delta primaire contre TWIN **−1,856 point**, IC95 % mensuel **[−3,136 ; −0,517]**. Contre le modèle linéaire +0,187 point, IC95 % **[−0,868 ; +1,271]**. À 128 fréquences le volume retardé reste devant (**53,402 %**). Ne pas choisir la largeur a posteriori.

Les probabilités du bras linéaire reproduisent exactement D1-1222. Deux relectures, CPU à un fil, réserve fermée. Nouveau décodeur et non nouvelle grammaire. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/h1_joint_split_kernel_d1_1223.py).
