# Cycle 36 · BATHY : volume aux niveaux de prix relatifs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/120c9e89742453d020c92bae672dd3166960b025/research/s3r_exotic/PROTOCOL_36_BATHY.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un profil de sept classes à 16, 64 et 256 heures décrit l'occupation relative de niveaux par rapport au dernier prix. Estimer du volume à partir du prix de clôture de la bougie est un proxy, pas une mesure transaction par transaction. Le témoin rotatif conserve les masses mais désaligne les volumes des niveaux de clôture.

| Année | Ancre | BATHY complet | Volumes tournés | Temps seul | Frugal |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,79 % | 53,80 % | 53,55 % | 53,60 % |
| 2018 | 56,66 % | 56,81 % | 56,91 % | 56,76 % | 56,66 % |
| 2019 | 55,60 % | 55,48 % | 55,46 % | 55,34 % | 55,64 % |
| 2020 | 56,00 % | 55,43 % | 55,51 % | 55,68 % | 55,84 % |
| 2021 | 53,63 % | 53,60 % | 53,46 % | 53,45 % | 53,60 % |
| Regroupé | 55,01 % | 54,99 % | 55,00 % | 54,92 % | 55,01 % |

**Résultat négatif.** À 54,99 %, le primaire est à −0,02 pp face à l'ancre et ne bat le volume tourné que deux années sur cinq. L'apport ponctuel de +0,07 pp face au seul temps passé dans les classes ne suffit pas à attribuer un signal au volume réellement aligné. Les trois seuils corrigés ne passent pas. Aucun 60 % atteint ou confirmé.

Contrôles de conservation des masses malgré la rotation, d'invariance aux facteurs prix/volume, de portées manquantes et d'intervention future ; bras ancre identique à MOORING ; replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.bathy --out exotic36`. [Métriques et provenance](metrics.json). Aucun jeu réservé ouvert ni données par cas publiées.

**Suite :** essayer les rangs de clôture sur une horloge événementielle M1 où les frontières découlent de la variation réalisée pendant l'heure déjà close, face à des frontières fixes à budget égal.
