# ZEC/USDT : le gain du retour strict ne se réplique pas en 2020

[Protocole](PROTOCOL.md) · [Code](check.py) · [Empreintes](sources.json) · [Agrégats](metrics.json)

12 archives de [Binance Public Data](https://github.com/binance/binance-public-data), toutes conformes aux empreintes publiées. 8 764 heures valides, 358 jours complets et trois lignes à clôture hors format écartées. Fenêtres contiguës, origine et cible UTC, aucune bougie ajoutée.

| Cible (S2 2020) | TRAIN / test | Rendements seuls | Retour strict | Corrigées / ajoutées | Borne basse delta strict | Retour simple | Borne basse delta simple |
|---|---:|---:|---:|---:|---:|---:|---:|
| H1 | 4287 / 4376 | 53.681 % | 53.278 % | 76 / 93 | -0.855 pt | 54.450 % | 0.136 pt |
| D1 | 122 / 152 | 52.153 % | 51.875 % | 5 / 5 | -1.863 pt | 55.486 % | -3.099 pt |

Le signal strict J+1 de 2021 (+2,531 points, quatre corrections sans dégradation) ne se répète pas : 43 émissions, dix décisions changées, cinq erreurs corrigées et cinq nouvelles ; l’équilibrage des classes donne un léger recul. Brier amélioré de 0,242616 à 0,241497, sans preuve directionnelle. Le témoin simple gagne à H+1 dans ce lot (+0,769 point, 164 corrections/130 dégradations), mais la borne était négative en 2021 ; côté quotidien, score ponctuel supérieur et borne négative. Ne retenir aucun gain stable.

Rejeu : adapter l’année du [script de collecte officiel employé pour le pilote](../20261214_world_zec_native_target/pull.sh) à 2020, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER sources.json`. Aucun prix ou cas unitaire publié et aucun accès à la réserve.
