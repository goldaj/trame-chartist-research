# D1 · Le même fichier FX ne donne pas les mêmes entrées selon la cadence simulée

Protocole préalable 116eee48fbf11653fd4d654758e07207cd2e1685. Observations Banque du Canada, deux horloges : parution quotidienne conventionnelle ou publication hebdomadaire simulée du dernier relevé de la semaine précédente. Cette dernière **n'est pas H.10**. Trois fixtures minuit passent ; 116 jours TRAIN et 93 jours MONITOR appariés, 637 replis exacts sur 730. Dans les 93 jours, la date observée par les deux horloges diffère chaque fois, et le croisement yen/franc change strictement de signe 42 fois.

| BA panel complet | Score | Réparations / dégradations |
|---|---:|---:|
| TWIN gelé | 56,403 % | — |
| Horloge quotidienne | 56,126 % | 6 / 9 |
| Horloge hebdomadaire simulée | 56,328 % | 5 / 6 |

Seulement 16 décisions diffèrent. Les deltas des deux bras contre TWIN ont des intervalles mensuels traversant zéro et le delta quotidien−hebdomadaire est [−1,206 ; +0,753] pp (percentiles 5–95). La cadence est donc une distinction du contenu réellement connu, sans preuve ici d’amélioration. Le petit masque n'autorise pas d'attribuer le léger avantage numérique à l'hebdomadaire ; ne pas choisir une convention sur ce score. Aucune réserve ni publication de résultats unitaires.
