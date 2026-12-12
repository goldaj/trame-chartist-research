# J+1 : prévoir un mouvement d’au moins 1 % n’aide pas à en choisir le sens

[Protocole](PROTOCOL.md) · [Code](check.py). **1 826 jours**, dont 1 261 avec mouvement réalisé ≥100 pb en valeur absolue logarithmique. Les RMS 7/20 jours sont calculés sur des clôtures déjà connues, passés en `log1p` dans l'implémentation avant fit, standardisation TRAIN et mêmes cinq plis/embargo. TWIN de sens reproduit à **54,521 %**, sans changer une décision ni le dénominateur.

| Entrée de la tête d'amplitude | BA de l'événement ≥1 % | Brier | Taux réel ≥1 % parmi haut/bas prédits |
|---|---:|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,22031 | — |
| Champs TWIN (autre cible) | 52,77 % | 0,21930 | 71,44 / 66,70 % |
| RMS 7/20 jours | **60,38 %** | **0,20261** | **75,58 / 55,21 %** (1 241 / 585 jours) |
| RMS retardés 7 jours | 56,92 % | 0,20941 | 73,41 / 59,83 % |

Le Brier RMS est meilleur que la fréquence TRAIN (delta **−0,01770**, IC par 60 mois **[−0,02502 ; −0,01102]**) et le retardé (**−0,00680 [−0,01024 ; −0,00348]**). Mais le **sens** de TWIN donne **54,49 %** dans les jours annoncés amples et **54,57 %** ailleurs. Le contraste d'amplitude réalisée trouvé [après coup](../20261212_d1_amplitude_contribution/REPORT.md) ne se transmet pas à ces deux groupes prévisibles. Aucun routeur évalué ou promu, **les 60 % de direction ne sont pas atteints**. La tête auxiliaire est un témoin utile si une grammaire propose de coder amplitude et direction séparément.

Même [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) renommé `twin_input.py` ; PYTHONPATH vers lecteur/racine, un fil CPU, `python check.py` depuis cache BTC épinglé. Préfixes et vrai minuit contrôlés, pas de réserve ni données individuelles publiées.