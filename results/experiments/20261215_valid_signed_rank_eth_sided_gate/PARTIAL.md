# Porte ETH retardée : protocole gelé, aucun score

Le fichier d’ETH/USDT D1 épinglé par le [test des clôtures décalées](../20261215_d1_eth_summary_1h_buffer/REPORT.md) n’est pas présent dans le cache de calcul au moment du rejeu. Les deux endpoints publics Binance testés n'ont pas répondu dans les fenêtres de 5–8 secondes. L’archive ETH/BTC présente en cache est une autre paire et n’a pas été substituée. Tant que l'empreinte D1 exigée n'est pas retrouvée, **aucun backtest du routeur n'est annoncé**.

Le [protocole](PROTOCOL.md) est gelé et le [script](check.py) a passé la compilation de syntaxe Python seulement. Il n’a pas exécuté les contrôles de données ou de performance. Reprendre uniquement avec le fichier exact, ou ouvrir une nouvelle expérience pour une autre source dûment qualifiée. Pas de demande d’intervention, de modification de la réserve ou de copie des cours.
