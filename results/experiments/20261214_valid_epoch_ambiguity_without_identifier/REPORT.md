# VALID · Attendre ne remplace pas un identifiant d’époque

L’heuristique d’attente attribue un taux à B dans les **8** motifs observables. Pourtant, dans chacun, il existe un monde sans aucun taux B, et dans **6** il existe un monde où le signe véritable de B est l’opposé. Ainsi, recevoir [−1,−1,+1] avec annonce entre les deux premiers laisse deux lectures : le +1 appartient à B, ou c’est une mise à jour A tardive après le −1 de B. L'observation elle-même ne départage pas ces lectures.

Une garantie explicite «aucune donnée A ne peut être livrée après l’annonce» ou un snapshot portant à la fois l’identifiant B et son taux lèvent l’ambiguïté dans ce modèle ; ils ne sont pas attestés pour la source observée. Le [contrôle natif BitMEX](../20261211_world_bitmex_native_updates/REPORT.md) mesure un décalage sur quelques échéances, pas un ordre global garanti. Étiqueter «non synchronisé» plutôt que remplir silencieusement. Aucune conclusion marché.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
