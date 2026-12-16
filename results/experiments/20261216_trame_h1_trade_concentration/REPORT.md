# BTC H+1 : concentration des tailles, arrêt avant le backtest

Le [protocole](PROTOCOL.md) exige au moins 4 jours TRAIN et 2 dans chacun des deux lots MONITOR, avec au plus 12 Mio par fichier. Les archives sont présentes, mais le plafond élimine les trois jours de septembre 2021 (entre 14,15 et 22,72 Mo). Les contrôles d’intégrité qualifient **4/6 jours TRAIN, 2/3 en 2020 et 0/3 en 2021**. Le test s’arrête ici, sans ouvrir de lignes de transaction ni de labels. Ce n’est pas un échec du signal, mais de la couverture sous budget.

Les six fichiers téléchargés totalisent 58 579 215 octets. Les autres ont été écartés sur leur taille déclarée dans les en-têtes HTTPS, avant téléchargement. [Collecteur](fetch.py) · [Tailles et empreintes](coverage.json). Réserve 2022–2026 fermée.