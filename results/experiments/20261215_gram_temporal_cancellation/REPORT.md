# GRAM · Les mêmes annulations ne signifient pas les mêmes délais

Les deux parseurs donnent toujours les mêmes dates d’émission et signes. Sur **1 107 chemins soldés**, la somme des délais est exactement identique, mais leur ordre change dans 530 cas (47,88 %) et le maximum dans 522 (47,15 %). Exemple : quatre pas négatifs puis quatre positifs produisent les délais 1/3/5/7 en LIFO, contre 4/4/4/4 en FIFO. Même somme 16, mais mémoire longue différente. Cette invariance de somme s’explique par durée totale = somme des dates de clôture − somme des dates d’ouverture, sans ouverture restante.

Sur **5 454 chemins avec reliquat ouvert**, la somme diffère déjà dans 2 592 cas : les annulations ne remontent pas aux mêmes ouvertures et les ouvertures restantes ne doivent pas recevoir une durée finale fictive. Le futur test devra opposer les délais, à dates et contenu appariés, et contrôler le reliquat. Aucun score de marché.

[Protocole](PROTOCOL.md) fixé à `202c00afacf3091d13744ee3f2aab263c3037ff0`, [mesures](metrics.json), [code](check.py), rejeu `python check.py`. Tous les préfixes des 6 561 mots vérifiés, aucune réserve ouverte.