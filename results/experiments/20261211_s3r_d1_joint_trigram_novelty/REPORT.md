# D1-1112 · Couple prix/volume inédit, motifs marginaux connus

Les dictionnaires de trigrammes sont gelés sur 24 jours entiers. Sur les huit lettres nouvelles, la frontière exige une association nouvelle de motifs marginaux familiers après un couple conjoint connu.

- **53,834 % de précision équilibrée contre 54,521 % TWIN**, 1 826 jours ; −0,686 point, IC mensuel 95 % [−2,063 ; +0,678]. Brier 0,247705 contre 0,247736. 1 483 clôtures (**81,2 %**), 125 décisions modifiées.
- Durée seule **54,394 %**, nouveauté conjointe quelconque **54,097 %**, ordre inverse **54,122 %**, sans garde **54,114 %**. La route sans fréquence volume donne 54,597 % brut, non confirmé. L’entraînement dès 2012 reste à 53,563 %. Le dépassement de 80 % de couverture ne se traduit pas par un gain à J+1 non plus.
- Trois contrôles UTC, double rejeu CPU exact. Bitstamp pré-2022, réserve 2022–26 fermée. Même grammaire qu’à H+1. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/joint_trigram_novelty_d1_1112.py) · [Mesures](metrics.json).
