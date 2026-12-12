# Kraken Spot : les exécutions historiques répondent, le curseur répète une ligne

[Protocole](PROTOCOL.md) · [Code](check.py). Deux requêtes publiques autorisées, plafonnées à 100 exécutions/lot sur BTC/USD spot ; ni clé ni compte. Début 2021-11-03 14:55 UTC. Les 200 lignes restent dans la fenêtre ; **199 identifiants distincts** car le dernier identifiant du lot 1 est aussi le premier du lot 2, au même instant représenté. Les deux pages sont triées et sans doublon interne ; fenêtre couverte par les réponses : environ 11 min. Cela ne prouve pas l'absence de trous de stockage ou de révision.

| Lot | Lignes | Achat/vente selon champ API | Curseur moins dernière seconde affichée, en ns | SHA-256 du corps |
|---|---:|---|---:|---|
| 1 | 100 | 57/43 | −8 | `41a7643500c5e17018b7eeccf08956b09d6bfc78e7480568b27f0919607e1e2a` |
| 2 | 100 | 34/66 | +48 | `4157477cfb5cca89603d2ed5eecc695e5c0cbf07e74ecb35f35a2126e1d29fc9` |

La différence est celle entre représentation décimale du timestamp des lignes et curseur opaque : **pas** une mesure de retard réseau. Conserver le curseur tel quel ; dédupliquer par (place, paire, identifiant), vérifier identité de contenu en cas de doublon et refuser un curseur bloqué. Ne pas supprimer arbitrairement une ligne de même timestamp ni ajouter automatiquement une nanoseconde reconstituée. Les côtés sont ceux du [schéma spot](https://docs.kraken.com/api-reference/market-data/get-recent-trades) ; confirmer leur sens économique exact avant de les utiliser comme pression agressive, et garder volume base et notionnel en unités distinctes.

Cette source est un **candidat à une nouvelle observation**, pas une preuve d’indépendance du signal vis-à-vis du prix Bitstamp. Étape suivante : période réellement bornée de plus d'une heure et contrôle des limites de réception à l'époque, collecte par pages à petit budget, aucun téléchargement massif ni publication brute. Pas de score H+1 ni de réserve ouverte. `python check.py` reproduit le test réseau en deux appels au plus ; un changement de corps doit être traité comme une différence de version ou de réponse.