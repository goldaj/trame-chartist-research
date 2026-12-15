# VALID · Une réponse exacte à minuit ne vaut que 73,59 % à 08 h

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Audit analytique des [1 824 paires BTC du diagnostic d’horloge](../20261215_d1_btc_utc_anchor_sensitivity/REPORT.md). Aucun modèle entraîné et aucun score TWIN recalculé à 08 h.

- Une suite de signes **parfaite sur la cible minuit**, notée sur la cible UTC 08 h sans rien changer, ferait **73,589 %** de précision équilibrée ; l’inverse **73,600 %**. Par année, la première comparaison va de 71,449 à 76,097 %. Ce n’est pas une baisse mesurée de modèle : c’est l’accord entre deux réponses différentes.
- Un oracle connaissant **les deux réponses** mais obligé de produire **le même signe pour la paire** peut faire au mieux **87,768 %** sur son moins bon des deux scores équilibrés. Il ne peut pas obtenir deux bons résultats sur le même désaccord ; la pondération de classe explique que ce plafond diffère de **86,842 %** en exactitude brute. En laissant deux décisions distinctes, cette borne ne s’applique plus.
- La matrice conjointe (605 baisses communes, 740 hausses communes, 238/241 divergences) est reconstruite sans cas individuel. Le calcul optimise seulement les nombres de signes assignés dans les deux cellules divergentes. Aucun choix n’est disponible en pratique à partir de cette matrice agrégée.

**Implication expérimentale :** avant tout transfert entre actifs ou fuseaux, figer le moment de décision, le moment de clôture et la cible, pas seulement la longueur `J+1`. Une différence de score entre deux horloges ne suffit pas à juger une grammaire. Le test ne remplace ni la cible TWIN minuit ni l’objectif 60 %. Rejeu `node check.cjs ../20261215_d1_btc_utc_anchor_sensitivity/metrics.json`, aucune donnée réservée.
