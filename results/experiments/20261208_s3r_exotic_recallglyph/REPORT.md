# H1-478 RECALLGLYPH — âge du dernier retour d'un motif
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/recallglyph_h1.py) · [Agrégats](metrics.json)

Associer le signe de la mèche au signe du corps change l'âge terminal du dernier retour dans 47,68 % des fenêtres ajustables. Dans 98,20 % de ces fenêtres, le glyphe terminal a déjà été observé ; le témoin corps seul atteint 99,93 %. Le motif est facile à retrouver, mais cela ne rend pas le mouvement suivant plus prévisible.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| Retour corps+mèche | 55,547 % | 0,245657 | 867 |
| Retour corps seul | 55,523 % | 0,245654 | 880 |
| Retour mèche décalée | 55,580 % | 0,245647 | 889 |
| Marges seules | 55,534 % | 0,245654 | 875 |
| CUT | 55,714 % | 0,245642 | 0 |

43 800 origines, dont 43 056 ajustables. Écart vs CUT −0,167 point, IC 95 % par mois [−0,299 ; −0,039] point. Ni gain vs CUT ni avantage établi des mèches synchrones sur les mèches décalées. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/recallglyph_h1.py exotic478/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet ; SHA-256 agrégat `c3c3acc98b6db8b0b49b0fe00364ee9b49cc834df793def8c1e775e434b4fb30`, archive privée `a16e45753770037e1ceca6628b51c6e109d6deb52e3acb8b6e3fa0bfdd097177`. Aucune prévision individuelle publiée.
