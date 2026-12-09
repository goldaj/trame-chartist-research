# H1-865 · QUEUEBANDS

**Aucun instantané historique contenant des bandes n’a été vérifié sur les quatre fenêtres essayées.** La table décrit les réponses de l’interface [publique de zoom](https://github.com/jhoenicke/mempool/blob/master/web/queue/db.php), pas un état de la file Bitcoin ni la disponibilité historique réelle.

| 10:00–10:10 UTC | Réponse observée |
|---|---|
| 1 décembre 2016 | Réponse structurée vide, zéro ligne reçue |
| 22 décembre 2017 | HTTP 503 |
| 1 juin 2019 | Réponse non qualifiée par le parseur |
| 20 avril 2021 | HTTP 503 |

L'échantillonnage ne démontre ni zéro transaction ni absence définitive des archives. Le 1er juin 2019 figurait parmi les dates manquantes du millésime utilisé dans [l’étude Fed de Cleveland](https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/working-papers/2022/wp2219.pdf#page=8) : ce n'est pas une validation des deux autres jours ni de l'état du serveur actuel. Pas de relance répétée ou de substitution silencieuse des frais minés aux frais en attente.

La fixture reste valide : à frais et taille totaux identiques, le premier million de vB peut porter un tiers ou deux tiers des frais. Si une source vérifiable devient disponible, le dernier groupe chevauché donne seulement un **intervalle** de masse, et la vue reste celle d’un seul nœud, sensible aux paquets et à sa politique de réception. Aucun cours ni label BTC chargé, pas de fit, pas de nouvel identifiant de grammaire.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreinte](metrics.json) · [Code](../../../research/token_grammar/queuebands_h1_865.py). Deux lectures identiques des observations archivées, sans nouvelle requête. Réserve 2022–26 fermée.
```sh
python research/token_grammar/queuebands_h1_865.py private_queue_cache replay local_queuebands.json
```
