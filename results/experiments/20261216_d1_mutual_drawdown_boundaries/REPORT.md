# D1 — Les coupes recul–restitution ne font pas mieux que le miroir

| Découpage J+1 | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Recul puis restitution | 52,386 % | 51,298 % |
| Miroir : rebond puis repli | 55,698 % | 54,066 % |
| Témoin à coupes h04/h12/h20 | **56,797 %** | 52,354 % |

Le recul et son miroir donnent deux codes différents dans 245 et 256 jours. La vraie direction n’en bénéficie pas : 23 et 26 corrections contre 41 et 42 nouvelles erreurs pour le bras principal. Son écart à TWIN est de −4,27 et −4,40 points (intervalles par mois [−10,95 ; +1,58] et [−7,99 ; −0,78]). Brier 0,245939 / 0,252452, contre 0,243257 / 0,249911. Le seuil n’utilise que l’amplitude connue de la veille précédente. Le témoin fixe laisse quatre heures ouvertes comme [précisé avant l’exécution](PRECHECK.md).

Horloge UTC et contrôles synthétiques passés. La fermeture est déterminée par les clôtures horaires, pas par l'ordre intra-bougie des mèches. Réserve fermée. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, parents [épinglés](../20261216_d1_signed_volume_bridge/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
