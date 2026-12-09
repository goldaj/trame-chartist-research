# D1-845 · WORLDCOPULA
Les trois blocs de marché sont-ils mieux prévus ensemble que séparément ? On conserve les agendas M2 et CPI, les valeurs macro et les probabilités des mots déjà apprises. On repondère seulement les trios de mots BTC, ETH et PAXG d’après la fréquence conjointe de leurs signes sur TRAIN. Le maximum du résultat est calculé exactement, pas approché en examinant seulement quelques trios. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/worldcopula_d1_845.py) · [Agrégats](metrics.json).

Sur **274 transitions** :
- Les blocs indépendants produisent **6 tokens exacts**, comme le couplage des trois marchés synchronisés. Retarder PAXG d’un jour lors de l’apprentissage en donne **7**. Aucun des 17 jours macro n’est entièrement prédit, quel que soit le décodeur.
- Perte pour le contenu des trois marchés **8,440 bits** avec couplage contre **8,440** sans (écart non arrondi +0,0006, IC par mois de −0,0194 à +0,0205). Le témoin PAXG retardé donne **8,429** bits ; le couplage synchronisé ne l’améliore pas. À poids égal des cinq blocs, 1,7903 contre 1,7902 sans couplage.
- Ici, le couplage contemporain ne délivre pas d’avantage établi sur la prévision du token complet. L’écart d’un seul token avec le contrôle retardé n’est pas à sélectionner comme modèle final.

182 fenêtres TRAIN strictement communes au vrai et au retardé ; le calendrier n’a pas regardé le masque futur. Normalisation exacte vérifiée contre l’énumération des 19 683 issues, et reproduction du score indépendant D1-844. Deux replays CPU finaux identiques ; réserve fermée, aucune prévision individuelle publiée et aucune mesure de direction.
