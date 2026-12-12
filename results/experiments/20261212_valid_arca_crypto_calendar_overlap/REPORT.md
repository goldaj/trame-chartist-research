# VALID — À J+1, 113 jours sur 365 sans recouvrement récent avec Arca

[Protocole](PROTOCOL.md) 9bb7c75. `python check.py`, calendrier officiel [NYSE Arca 2021](https://ir.theice.com/press/news-details/2018/NYSE-Group-Announces-2019-2020-and-2021-Holiday-and-Early-Closings-Calendar/default.aspx), heure de la séance régulière convertie de New York vers UTC. L'hypothèse 30 minutes sert uniquement à simuler l'admission. Fermeture anticipée du 26 novembre à 18 h UTC, 166 clôtures à 20 h et 85 à 21 h, aucun cours lu.

Sur 365 minuits UTC de 2021 :
- **252** fenêtres partiellement communes entre le dernier rendement Arca de clôture à clôture et les 24 h crypto finissant à l'origine : 18 h (1), 20 h (166), 21 h (85). Aucune exactement alignée.
- **113 (31,0 %)** sans recouvrement et avec dernière clôture de plus de 24 h ; âge maximal 76 h. Le dernier rendement financier sous une date donnée peut donc ne contenir aucun prix des dernières 24 h crypto.
- Supposer « 21 h UTC partout » décale 167 clôtures ; « 20 h UTC partout » en décale 86 ; « 16 h UTC partout » toutes. Dates exactes et état fermé indispensables avant une comparaison avec GLD.

Ce sont des fenêtres calculées d'après le calendrier, pas des observations de GLD ni une mesure de direction. Les 365 origines de calendrier ne sont pas des cibles de backtest. Réserve fermée.
