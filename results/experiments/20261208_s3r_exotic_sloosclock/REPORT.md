# H1-471 · SLOOSCLOCK : la Fed imprime 14 h ET sur les trois bulletins

Les PDF liés par [les synthèses et tableaux d’époque](../20261208_s3r_d1_sloosvintage/REPORT.md) déclarent une diffusion à **14 h, heure de l’Est**, à chacune des trois dates. La conversion tient compte du changement saisonnier.

| Bulletin | Diffusion déclarée en UTC | Première heure pleine strictement postérieure |
|---|---:|---:|
| [4 mai 2020](https://www.federalreserve.gov/data/documents/sloos-042020-fullreport.pdf) | 18 h | 19 h |
| [3 août 2020](https://www.federalreserve.gov/data/documents/sloos-202007-fullreport.pdf) | 18 h | 19 h |
| [9 novembre 2020](https://www.federalreserve.gov/data/documents/sloos-202010-fullreport.pdf) | 19 h | 20 h |

Ces heures sont déclarées, pas des latences mesurées. Pour le bulletin d’avril, l’URL supposée au format année–mois renvoie 404 ; le lien exact de la synthèse, au format mois–année, est valide et épinglé. Trois événements ne permettent pas un test de direction fiable. Aucune jointure ni nouveau score BTC.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_exotic/sloosclock_h1_471.py), [empreintes et agrégats](metrics.json). Deux répliques identiques ; `python research/s3r_exotic/sloosclock_h1_471.py` nécessite les PDF officiels et le cache D1-386. Réserve fermée.
