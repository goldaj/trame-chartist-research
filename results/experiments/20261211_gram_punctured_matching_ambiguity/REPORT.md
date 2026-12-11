# GRAM · Les délais 1 ou 3 ne lèvent pas l’impossibilité

Sur tous les mots binaires de 4 à 12 pas, ni rayon continu ni délais **1 ou 3 seulement** ne donnent de passage d’un appariement ambigu à un unique. Le décroisement peut être interdit à première vue : relier + aux positions 0/1 et − aux positions 2/3 admet les délais **3,1**, mais pas **2,2**. Cela ne suffit pas à produire la frontière recherchée.

Pourquoi : les délais impairs séparent la paire « + pair / − impair » de « + impair / − pair ». À l’intérieur de chaque groupe, tout décroisement conserve la parité impaire et la borne continue ≤3. Le même argument de persistance que D1-1225 s’applique donc dans chaque groupe. Deux exécutions identiques, aucun ajustement ni marché. Il faudrait une autre contrainte, pas une simple suppression des délais pairs. [Protocole](PROTOCOL.md) · [Code](witness.js) · [Métriques](metrics.json)
