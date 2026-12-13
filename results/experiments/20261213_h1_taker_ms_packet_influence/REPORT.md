# H+1 — une milliseconde peut retourner le signe de la dernière minute

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Garde temporelle précédente](../20261213_h1_taker_last_minute_uncertainty/REPORT.md)

Binance spot BTC/USDT, mêmes **72 dernières minutes d'heure** des 1, 8 et 22 novembre 2021. Chaque cas comporte des transactions partageant au moins un horodatage. On retire un groupe de même milliseconde ou une transaction, sans supposer de paquet réseau.

| Retrait rétrospectif | Bascule stricte du flux net |
|---|---:|
| Milliseconde au plus fort flux net de même signe | 16/72 (22,22 %) |
| Plus grosse transaction de même signe | 6/72 (8,33 %) |
| Milliseconde au volume brut maximal sans regarder le signe | 12/72 (16,67 %) |

Aucun zéro après retrait. Le retrait des cinq **dernières** secondes faisait changer 10/72 signes ; le retrait d'une milliseconde n'est pas équivalent à ce retard ni forcément proche de la fin. Il mesure la concentration ex post, et les deux premiers retraits choisissent le sens avec le flux final : ce ne sont pas des décisions causales. Le troisième contrôle dépend encore du volume observé pour toute la minute. Pour une future grammaire, traiter cette sensibilité comme un motif d'abstention à valider avec réception et cibles appariées, pas comme une correction démontrée. Empreintes sources et convention preneur vérifiées, deux replays exacts. Aucun score, aucune réserve. Agrégats sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les [conditions Binance Vision](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md).