# D1-1100 · Un seul changement hors optimum

Port journalier de H1-1200 : on coupe au premier coût exact à un basculement au-dessus de la corde zéro/deux, si un préfixe précédent a donné un gain à deux sans ce défaut. La fenêtre ne lit que les jours UTC clos; même protocole et comparaison avec TWIN.

- **53,512 %** de précision équilibrée contre **54,521 %** pour TWIN, sur 1 826 jours ; différence −1,008 point, IC mensuel 95 % [−2,131 ; +0,134]. Brier 0,247661 contre 0,247736.
- 730 clôtures de motifs (40,0 %), 127 décisions modifiées. Durée seule 53,529 %, gain seul 53,631 %, sans garde 53,656 %, ordre inversé 53,699 %. La meilleure variante locale brute, histogramme à 54,614 %, est un témoin et ne valide pas la frontière.
- Conclusion : ni le caractère « non soutenu » du coût, ni la garde n’établissent un gain. Pas de nouvelle entrée au registre : même règle que H1-1200.

[Protocole gelé](PROTOCOL.md) · [Mesures](metrics.json) · [Script](../../../research/token_grammar/unsupported_switch_budget_d1_1100.py). Précontrôle UTC sur trois dates dont changements d'heure, puis deux exécutions CPU monofil (sorties agrégées identiques). Source Bitstamp horaire et empreintes dans metrics.json ; réserve 2022–26 fermée.
