# H1-144 · FAN

**Les rayons de support ne battent pas CUT.** Sur 43 800 origines, la pente maximale et minimale vers les points passés, avec leurs deux âges, donnent **55,57 % contre 55,71 %** pour CUT (−0,15 point ; IC apparié mensuel 95 % [−0,28 ; −0,02]). Le candidat ne gagne aucune des cinq années contre CUT. Le témoin qui décale l'ordre des rendements fait presque exactement pareil.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + rayons FAN | 55,567 % | 0,245726 |
| CUT + mêmes rayons après rotation causale des rendements | 55,558 % | 0,245631 |
| CUT + distances aux extrêmes, sans division par l’âge | 55,447 % | 0,245624 |

Le choix du contact change par rapport à l’extrême de prix sur 29 009 cas pour la borne haute, 28 157 pour la borne basse et **41 167 (94,0 %)** pour au moins une des deux. La géométrie encode donc autre chose qu’un simple âge du minimum/maximum historique, mais pas un signal supérieur à CUT. Algébriquement, ce sont des extrema de rendements moyens sur 20 horizons, pas une nouvelle loi de marché.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_144_FAN.md) · [Code](../../../research/s3r_exotic/fan.py) · [Mesures](metrics.json). Fixtures séparant rayons et extrêmes à géométrie contrôlée, causalité et échelle validées. CUT reproduit exactement et deux exécutions identiques octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.fan --manifest input-manifest.json --out exotic144`. Réserves intactes.
