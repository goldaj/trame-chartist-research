# H1-621 BRIDGECOST — quelle liaison est la plus coûteuse à effacer ?

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/bridgecost_h1.py)

La distance est nulle si deux plages de mèches se touchent. Sinon, le token encode quelle paire de signes porte la séparation et la distance relative à l'étendue de la fenêtre. La fixture montre que permuter seulement les distances change la liaison sans changer le multiensemble. Modifier les prix après la borne n'a aucun effet.

Sur 43 056 fenêtres ajustées, il n'y a que **30 jonctions disjointes sur 129 168** (0,023 %), dans 30 fenêtres. Les recouvrements des fenêtres empêchent de traiter ces 30 cas comme indépendants. Par rapport au témoin, 27 champs d'attachement changent et **aucune des 43 800 décisions** ne change. Marge seule, témoin et candidat : 55,642 %, contre 55,714 % CUT. Brier candidat 0,245575 vs 0,245642 ; le témoin est identique à dix décimales. Écart −0,072 point vs CUT, IC mensuel 95 % [−0,243 ; +0,104].

Le signal était presque toujours nul : exclure ce mécanisme sous cette définition, ne pas réoptimiser la condition de disjonction sur le même lot. Deux replays exacts, réserve fermée.
