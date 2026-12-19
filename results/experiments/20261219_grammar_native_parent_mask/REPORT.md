# Une bougie horaire clôturée lève la plupart des ambiguïtés créées par un masque minute

Test d'ingénierie sur **120 heures Bitstamp BTC/USD** du 1 au 5 octobre 2018, avec HLCV horaires appariés. Dans chacune, on masque tour à tour chacune des 60 minutes, en gardant la même ancre et le même seuil de ±20 pb. Les **7 200 masquages** partagent les mêmes heures et ne sont pas des observations de marché indépendantes.

| Information admise | Premiers passages ambigus |
|---|---:|
| Sous-bougies seules | 3 727 (51,76 %) |
| Sous-bougies + enveloppe H1 déjà reçue | 189 (2,63 %) |

L'enveloppe résout **3 538** ambiguïtés sur 3 727, sans éliminer le vrai signe dans aucun cas. Elle peut certifier le sens sans indiquer la minute, et ne doit être utilisée qu'une fois le reçu de la parente acquis. Il n'y avait pas de double premier passage intrinsèque sur les heures complètes de ce lot ; ce n'est pas une garantie sur un autre historique. On simule une minute manquante, pas le taux réel de panne, ni une disponibilité horaire historique attestée.

**Décision :** garder l'enveloppe comme un contrôle d'intégrité et une contrainte après clôture, jamais comme source pour réécrire une prédiction passée. Deux calculs identiques. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](aggregate.json). Aucun score BTC ni prix de réserve.
