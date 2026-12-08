# H1-633 REFRACTORY — le rythme garde un temps muet après l'accent

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/refractory_h1.py)

La médiane des huit corps qui précèdent détermine les accents dans les huit derniers. Un accent retenu rend l'heure suivante muette, puis l'écoute reprend. Le témoin filtre après circularisation et restitue chaque accent choisi à sa place, et le contrôle fixe écoute une heure sur deux. Les mêmes accents bruts figurent dans les marges. La fixture fixe la densité brute et fait varier la disposition ; les accents déjà émis ne bougent pas si le suffixe change.

**114 612 / 168 596 accents** sont retenus (68,0 % ; fenêtres recouvrantes). 14 238 signatures et **82 décisions** divergent du témoin.

| Bras | Précision équilibrée |
|---|---:|
| Silence après accent | 55,583 % |
| Phase roulée | 55,607 % |
| Silence une heure sur deux | 55,588 % |
| Marges seules | 55,588 % |
| CUT | 55,714 % |

Face à CUT : −0,131 point, IC mensuel 95 % [−0,274 ; +0,010]. Brier nominal 0,245518 vs 0,245642 CUT ; le témoin roulé fait mieux avec 0,245515. Ce rythme ne permet pas de confirmer un gain. Deux replays exacts, réserve fermée.
