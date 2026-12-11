# D1-1207 · Le canal d’expiration coûte plus que l’histogramme

Sur les **1 826 jours**, expiration typée **52,885 %** contre **54,521 %** pour TWIN, delta **−1,636 point**, IC95 % apparié par mois **[−3,217 ; −0,029]**. 249 décisions changent. Histogramme 54,377 %, durée seule 53,393 %, volume retardé 53,944 %. 832 fenêtres ferment (45,56 %) ; ce n’est donc pas une disparition de la frontière, et la lecture riche sous-performe les témoins.

Précontrôle UTC, 72 rendements/volumes en arrière de t−2d, fixtures de polarité et duplication OK. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_typed_expiry_d1_1207.py SORTIE`. Même grammaire que H1-1308 ; pas d’incrément canonique. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).