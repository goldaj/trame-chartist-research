# Horloges imbriquées : un retard fixe ne neutralise pas toujours l’information
[Protocole](PROTOCOL.md) · `node gate.js` · sorties identiques. Deux courbes factices partagent un motif de sept pas ; le signe à récupérer est construit à partir de leur décalage. Le score est le maximum de décodage sur cette grille, pas une prévision.

| Horloge de la seconde courbe | Courbe seule | Paire de mots | Token de phase relative | Taille du vocabulaire paire → phase |
|---|---:|---:|---:|---:|
| Exact | 7/14 | 14/14 | 14/14 | 14 → 2 |
| Erreur fixe +2 | 7/14 | 14/14 | 14/14 | 14 → 2 |
| Jitter −1/0/+1 | 21/42 | 35/42 | 35/42 | 35 → 5 |
| Jitter uniforme 7 phases | 49/98 | 49/98 | 49/98 | 49 → 7 |

Avec un retard fixe, le décodeur ajusté reconnaît les deux décalages possibles à de nouveaux emplacements ; un témoin « entraîné à nouveau sur le retard » ne garantit donc pas que le signal étudié a disparu. Le jitter à trois positions crée une classe ambiguë sur cinq pour la phase relative (les deux signes peuvent coïncider). Le jitter uniforme lui retire toute information sur la cible construite. La phase relative compresse la paire sans perte de ce signal dans la fixture. La phase d’une seule courbe et le contenu sans ordre ne font jamais mieux que 50 %.

**Test de méthode :** dans une future expérience réelle, conserver le décalage fixe comme témoin de latence, et ajouter une perturbation préspécifiée des alignements à calendrier et masque de disponibilité constants, sans donner au modèle la perturbation cachée. Un témoin réel doit éviter les données postérieures à l’origine et préserver les caractéristiques du marché qu'il ne cherche pas à supprimer. Aucun résultat de marché ni réserve lue.
