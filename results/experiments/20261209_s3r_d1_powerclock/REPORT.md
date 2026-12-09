# D1-723 POWERCLOCK · Un prix de livraison n’est ni l’heure du prix ni sa première édition
 
Le [marché day-ahead de NYISO, P-2A](https://oasis.nyiso.com/DAM_LBMP_ZONE) distingue la date de livraison et la dernière modification du fichier, et précise que l’archive intègre les corrections. Le [tarif](https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing100/100FilingSections/MST%204.2%20Energy%20STR%20-%20redline_4051.htm) prévoit un processus de planification terminé avant 11 h la veille ; ce n’est pas une preuve d’accès au fichier public originel à cette heure. Même un prix du lendemain pourrait être une information légitime s’il est effectivement publié la veille ; recopier le dernier prix archivé à l’identique dans un backtest ne le démontre pas.
 
**0/4 fichiers quotidiens obtenus.** En mars et novembre 2021, les quatre demandes directes et deux demandes d’archives mensuelles renvoient **HTTP 503** depuis l’environnement de recherche. Aucun tarif ni ligne N.Y.C. lu : cette réponse ne prouve pas l’absence du fichier.
 
Le calendrier indépendant confirme la fixture : **24, 23, 24 et 25 heures UTC** pour les quatre jours fixés ; le 14 mars n’a pas de 02 h locale, et les deux 01 h du 7 novembre se placent à **05 h et 06 h UTC**. Ce sont des comptes de calendrier, non des observations de l’archive. Ne pas dédupliquer l’heure d’automne ni créer l’heure de printemps. Route suspendue sans première édition, archivage distinct ou preuve de non-révision. Rien ne permet encore de lier ces prix au BTC. Deux sorties identiques, aucun cours lu, réserve fermée, aucun ordre.
 
[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Code](../../../research/token_grammar/powerclock_d1_723.py) : `python research/token_grammar/powerclock_d1_723.py power723/source`.
