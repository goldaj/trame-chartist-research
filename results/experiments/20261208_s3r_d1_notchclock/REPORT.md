# D1-539 NOTCHCLOCK — une ponctuation par sortie du couloir d'ouverture

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/notchclock_d1.py)

La première clôture hors du couloir des quatre premières bougies, entre les bougies 5 et 12, clôt un préfixe. On lit le suffixe jusqu'à la borne 16. Le témoin à durée égale relit ce même nombre de bougies quatre pas plus tôt, toujours à l'intérieur du passé ; le témoin fixe lit les quatre dernières sur le même masque. Deux chemins à même couloir franchissent à des dates différentes ; muter ce qui vient après le franchissement ne le déplace pas.

**1 387 / 1 706** fenêtres ajustées (81,3 %) ont une rupture. Le témoin de même durée change le token dans 1 387 cas et le modèle dans 209 décisions sur 1 826.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Suffixe vrai | 52,436 % | 0,248255 |
| Même durée, quatre bougies plus tôt | 52,453 % | 0,248624 |
| Quatre dernières bougies | 52,325 % | 0,248008 |
| Marges seules | 53,241 % | 0,248334 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, −2,085 points, IC mensuel 95 % [−4,187 ; +0,016]. Les coupes changent le contenu sans gain contre leurs durées témoins. Deux replays exacts, aucune réserve.
