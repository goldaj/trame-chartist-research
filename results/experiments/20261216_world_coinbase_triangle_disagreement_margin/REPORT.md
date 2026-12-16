# WORLD — Les écarts ETH/BTC ne se résument pas aux rendements quasi nuls

Sur la semaine de stress de mars 2020, **16 des 18 désaccords horaires** entre natif et synthétique surviennent quand au moins un rendement est à 10 points de base ou moins de zéro. **Deux désaccords sur 134** subsistent quand les deux amplitudes dépassent 10 pb. En août 2021, les deux désaccords sur 166 ont un rendement exactement nul dans l’une des deux séries. Le seul désaccord à H24 est aussi à l’intérieur de la marge 10 pb. Ces tolérances servent à décrire, pas à sélectionner un filtre.

| Part des signes qui divergent lorsque les deux amplitudes dépassent 10 pb | Mars 2020 | Août 2021 |
|---|---:|---:|
| H1, temps identiques | 2/134 | 0/140 |
| H1, pièce BTC retardée d’une heure | 55/141 | 44/135 |
| H24, temps identiques | 0/139 | 0/142 |
| H24, pièce BTC retardée d’une heure | 18/136 | 10/137 |

Les dénominateurs changent quand la tolérance est appliquée séparément au témoin et à la comparaison synchrone, mais le jeu d'heures avant ce filtre est identique. Les fourchettes OHLC du marché natif et du ratio se recouvrent **168/168 heures** par semaine ; pourtant la clôture du ratio sort de la fourchette native **14/168** et **8/168** fois respectivement. Les extrêmes des marchés n'ont pas la même heure de transaction ; cette fourchette élargie n'établit aucune exécution simultanée.

L’horloge ne se remplace donc pas par une marge de tolérance. Ne pas traiter une étiquette proche de zéro comme une direction certaine, et ne pas fusionner les deux sources. Six SHA-256 vérifiés ; pas de nouvelle requête, de fit ou de réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes complets](results.json) · [Parent et empreintes](../20261216_world_coinbase_triangle_scale/REPORT.md).
