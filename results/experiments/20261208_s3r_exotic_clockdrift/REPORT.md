# H1-627 CLOCKDRIFT — deux horloges civiles ne changent pas ensemble

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/clockdrift_h1.py)

La porte civile s'ouvre du lundi au vendredi quand Paris et New York ne sont pas séparés de six heures. Décrire le jour par la phase UTC et trois mesures de forme récentes. Dans les deux bras d'interaction, les portes exacte et décalée figurent dans les marges ; seule change celle que l'on multiplie par forme et phase. Aucune séance de marché supposée. Les fichiers de fuseau sont épinglés par empreinte.

Les deux portes sont actives dans **2 040** des 43 056 fenêtres ajustées (4,74 %) chacune ; elles divergent dans 2 400 fenêtres. Seulement 59 décisions changent entre les deux bras sur 43 800 origines.

- Interaction vraie : **55,672 %** ; décalée : **55,678 %** ; marges : **55,699 %** ; CUT : **55,714 %**.
- Contre CUT, −0,042 point, IC mensuel 95 % [−0,228 ; +0,134]. Brier nominal 0,245523 contre 0,245642 ; les marges font aussi bien.
- La porte n'établit ni effet causal du changement d'heure ni gain lié à son calage exact.

Deux replays CPU exacts, aucun accès réserve.
