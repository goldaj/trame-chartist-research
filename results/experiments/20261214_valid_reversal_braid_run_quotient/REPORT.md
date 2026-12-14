# VALID · La tresse de retournements est un compteur de blocs enrichi

L'automate des deux sous-séquences disjointes et une règle sur les longueurs de blocs produisent exactement la **même première fermeture sur 59 049 mots ternaires de 10 pas** : 16 392 ferment, dont 4 098 à quatre blocs, 8 196 à cinq et 4 098 au sixième. Les 42 657 autres restent ouverts. Les silences laissent l'horloge avancer mais ne changent pas les blocs.

Pourquoi l'équivalence est exacte aussi au-delà de la fixture :
- Jusqu'à trois blocs, l'un des deux motifs manque. Avec quatre blocs A–B–A–B, les deux motifs doivent chacun traverser les blocs intérieurs, donc chacun doit avoir deux lettres. Ces tailles suffisent aussi en affectant une lettre de chaque bloc intérieur à chaque motif.
- Avec cinq blocs A–B–A–B–A, les trois lettres B nécessaires ne peuvent venir que des blocs 2 et 4. Si l'un est double, prendre une B de chaque bloc pour B–A–B avec une A centrale ; utiliser la B restante et les deux A extérieures pour A–B–A.
- Six blocs suffisent : les trois premiers donnent un motif, les trois suivants l'opposé.

La collision du [pilote GRAM](../20261214_gram_disjoint_reversal_braid/REPORT.md) prouve donc une différence par rapport au **nombre** de transitions, mais pas par rapport à ce petit état de longueurs (saturées à deux). Si un pilote sur marché utilise uniquement l'instant de fermeture, un décodeur ne peut pas attribuer un gain à la « tresse » plutôt qu'à ce calcul identique. Un appariement choisi ou une statistique interne à la tresse serait une nouvelle hypothèse. Aucun marché, label, score ou réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
