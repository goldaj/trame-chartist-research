# VALID — l'amplitude explique une partie, pas tout le recul

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Test initial](../20261213_d1_train_close_stability/REPORT.md)

Le filtre d'ancrage conserve **34–37 %** des exemples du quartile des plus faibles amplitudes et **92–94 %** du quartile des plus fortes. Le témoin nouvellement apparié par classe, période **et quartile d'amplitude** reproduit une grande part de l'écart de composition : dans le dernier pli, l'amplitude absolue logarithmique moyenne est de 3,45 % pour ce témoin, contre 3,52 % pour le filtre et 2,80 % pour le témoin sans amplitude.

| Mêmes 1 826 jours J+1 | BA | Brier |
|---|---:|---:|
| TWIN complet | 54,521 % | 0,247736 |
| Témoin classe + trimestre | 52,576 % | 0,248396 |
| Témoin classe + trimestre + amplitude | 51,501 % | 0,249653 |
| Labels stables sur 16 ancrages, TRAIN seul | 47,380 % | 0,257699 |

L'appariement d'amplitude réduit l'écart filtre–témoin de 5,196 à **4,120 points**, sans le faire disparaître. Ce n'est pas une attribution causale : les distributions internes aux classes restent distinctes et les dates au sein de chaque strate ne sont pas identiques. Ne pas durcir le filtre sur les mêmes jours ; conserver toutes les cibles et distinguer l'impact de l'amplitude d'un signal utilisable avant prévision. TWIN et deux bras préexistants reproduits exactement ; deux replays, réserve fermée.