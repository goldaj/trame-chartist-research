# Test de stabilité causale des frontières

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/6a2616a8f87d24022aefb92a6a0d0e44d82839b6/research/glass_ceiling/20261227_prefix_stability_gate/PROTOCOL.md), cinq modes, 511 mots et 4097 couples mot/préfixe par mode ; **20485 comparaisons**. Toutes les vérifications de reconstruction, ordre des événements et fin≤émission passent. Les deux contrôles volontairement incorrects échouent comme prévu.

| Mode | Échecs | Couples |
|---|---:|---:|
| FIX2 | 0 | 4097 |
| DYN | 0 | 4097 |
| DYN-FLUSH | 2100 | 4097 |
| RUN-RETRO | 1538 | 4097 |
| RUN-CAUSAL | 0 | 4097 |

**Critère** : pour tout flux w et préfixe p, E(p) = restriction par date d'émission de E(w) à |p|. Comparaison des bornes, mot, règle et date. Il est nécessaire pour un parseur déterministe append-only qui ne consulte que le passé : l'état et toutes transitions jusqu'à |p| sont alors identiques par induction. Réciproquement, si le critère tient pour tout préfixe de tout flux dans le domaine, définir les événements nouvellement émis par E(p+b) moins E(p) donne un transducteur causal au sens observationnel ; cela ne borne ni mémoire ni coût de calcul. Le test fini ne prouve pas cette propriété pour un parseur arbitraire hors domaine. Pour FIX2 et DYN, l'induction découle de la décision prise à chaque bit, en conservant la règle fixée lors de la fermeture précédente. Pour RUN-CAUSAL, l'émission est au premier bit de rupture, jamais à la fin antérieure du run.

- DYN-FLUSH : sur mot 00, lire seulement 0 déclare un token clos à t=1 ; lire 00 ne le déclare pas. Interdire la clôture définitive artificielle à fin de lot.
- RUN-RETRO : sur mot 01, la lecture de 0 seule n'a rien clos, mais la lecture complète annonce un événement prétendument émis à t=1. Le vrai événement ne devient connu qu'à t=2. **Date de fin et date de disponibilité doivent être des champs distincts**.
- RUN-CAUSAL : la frontière géométrique est identique à RUN-RETRO, mais l'horodatage d'émission est correct ; comparaisons toutes réussies.

Recommandation pour les futures grammaires dynamiques : intégrer ce contrôle de préfixe avant marché, comparer un préfixe avec suffixes adverses, qualifier le timestamp réellement accessible du token. Une frontière peut être située dans le passé mais informativement nouvelle au présent. Ajouter couverture de lacunes et d'égalité si le domaine réel le requiert. 20 485 fixtures synthétiques, zéro observation financière, aucun backtest.  
