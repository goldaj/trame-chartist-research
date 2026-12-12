# Un jour de garde change 7,57 % des états communs de la courbe VIX

[Protocole](PROTOCOL.md) · [Code](check.py) · [Qualification](../20261212_world_vix_term_launch_gate/REPORT.md). Les deux séries Cboe sont lues en clôture de séance, activation à minuit UTC suivant ou une journée plus tard, sans remplissage au-delà de 24 heures. La [notice SEC contemporaine de février 2014](https://www.govinfo.gov/content/pkg/FR-2014-02-06/pdf/2014-02504.pdf#page=2) confirme une diffusion au moins quotidienne de VXST dès octobre 2013 ; elle ne permet pas de reconstituer chaque heure de publication. Ce délai est un garde-fou, pas une preuve d'heure de réception.

- **2 077** jours couverts dans l'hypothèse minuit, **2 076** avec une journée de garde additionnelle ; **1 625** communs, dont **123 (7,57 %)** changent d'état de pente.
- Après deux éditions successives où le VIX9D est au-dessus du VIX3M, **49** premières confirmations. Pour **8** confirmations, les deux séances ne sont pas espacées d'un seul jour de calendrier. Les week-ends ne fournissent donc jamais de nouvelle confirmation.
- Préfixe apparié local jusqu'au 31 décembre 2021 avant activation, SHA-256 `def7d70cc558ccd52880cf6aa651fde5f0fd73213c824b0aff8873106ab750e4`. Pas de séries Cboe republiées ni de labels.

Prochaine comparaison : séparer disponibilité, état de pente et confirmation ; conserver le même support lorsque l'on mesure l'effet du retard. Rejeu sans stockage : `python results/experiments/20261212_world_vix_term_causal_grid/check.py`.