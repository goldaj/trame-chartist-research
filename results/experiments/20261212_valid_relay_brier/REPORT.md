# Le relais ouvert ne valide pas non plus un gain de calibration

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote gelé](../20261212_d1_risk_relay_open/REPORT.md). Sur **748 jours**, le Brier du relais strict est inférieur de **0,001699** au bras calibré sans relais, mais l'intervalle de la différence est **[−0,004872 ; +0,001479]**, compatible avec zéro. Le contraste contre TWIN brut est aussi incertain : **−0,001824 [−0,005024 ; +0,001388]**.

L'écart brut de Brier reste négatif sans chacune des trois années. L'état ouvert contribue pour −0,000372 au total et les autres états pour −0,001327, avec les poids d'origine ; on ne peut pas attribuer toute l'amélioration descriptive aux épisodes de relais. Aucune promotion ni réglage modifié ; aucun prix ou résultat par cas republié.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_relay_brier/check.py PILOTE_RELAIS GRAMMAIRE_RELAIS PRÉFIXE_CBOE`.