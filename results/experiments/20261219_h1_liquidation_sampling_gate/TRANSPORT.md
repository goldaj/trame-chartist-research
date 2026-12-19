# Première acquisition : deux délais dépassés

[Protocole borné](REPORT.md). Tentatives distinctes pour le 1er avril et le 1er septembre 2021 sur `https://datasets.tardis.dev/v1/binance-futures/liquidations/2021/MM/01/PERPETUALS.csv.gz`. Limites : 10 s par fichier, au plus 2 redirections, plafond 12 Mo. Les deux appels ont expiré (curl 28, aucun statut HTTP final ni octet reçu) ; aucun gzip complet, aucun hash et aucun agrégat. Cela ne démontre ni l'absence de fichiers ni la couverture réelle.

Une seule reprise bornée sur ces deux URL est possible après au moins une minute si le contexte le permet. Sans deux fichiers intègres, ne pas comparer avant/après, ni interpréter une absence de lignes. Aucun score, réserve inchangée.