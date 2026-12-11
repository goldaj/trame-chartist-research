# GRAM — La forme survit-elle au déplacement des coupes ?

Déplacer seulement les bordures internes ne change ni les données ni les extrémités. Sur **262 144** mots, le découpage central détecte une opposition fin/grossier dans **36 092** mots, l’unanimité des trois découpages dans **934** (2,59 % du support central). Les fermetures unanimes se produisent toutes au dernier bloc. Au moins un découpage détecte une opposition dans 143 248 mots ; la majorité dans 29 098. **108 784** mots changent de première frontière ou de présence en utilisant l’union plutôt que le centre.

La variante robuste est donc rare dans cette fixture. Il faut comparer à un témoin « toujours au dernier bloc » sur le même support et conserver la lecture centre seule. Validation synthétique, pas de performance BTC ni d’entrée canonique à ce stade.

[Protocole](PROTOCOL.md) · [Métriques et contre-exemples](METRICS.json) · [Code](../../../research/trame_parallel/gram_phase_consensus_hidden_area.js).
