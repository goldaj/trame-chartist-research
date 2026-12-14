# Or et BTC · La même grammaire ne gagne sur aucune des deux courbes

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **491 dates d’ajustement 2017–18** et **756 séances de test 2019–21 appariées**, prendre la clôture GLD et échantillonner le BTC à 17 h New York (dernière minute terminée). L’or suit la prochaine séance, le BTC ici aussi suit le calendrier de l’or : ce n’est pas TWIN ni un score BTC à minuit UTC. GLD est un proxy, non l’once physique. Aucun cours de week-end inventé, ni heure exacte de réception GLD supposée vérifiée.

| Cible | Modèle simple | + Retour par saut | Borne basse du gain | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| GLD | 48,821 % | 47,833 % | −2,837 pts | 32 / 42 |
| BTC | 55,837 % | 55,713 % | −2,137 pts | 33 / 34 |

Sur les 594 écarts d’un jour civil, le BTC simple fait 57,596 %, contre 49,379 % sur les 162 écarts plus longs ; ce contraste est descriptif et ne prouve pas un effet du week-end. La grammaire fait 57,683 % pour les écarts d’un jour (borne de gain −2,159 pts), pas davantage de preuve. Le Brier se dégrade pour GLD et diminue légèrement pour BTC. Cette comparaison à modèle et calendrier communs ne montre pas que l’or soit plus facile à prévoir ; elle n’isole pas la microstructure ou la qualité des mesures. Continuer avec un troisième actif séparé plutôt que choisir une fenêtre gagnante parmi les 756 dates.

Rejeu offline : `python check.py ARCHIVE_OFFICIELLE_GLD.xlsx DOSSIER_BITSTAMP_M1`. Données épinglées au code, pas de prix ni de cas individuels republiés, aucune réserve utilisée.