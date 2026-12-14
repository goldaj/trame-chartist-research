# D1 · Le désaccord Cboe n’isole pas assez les erreurs de TWIN

Protocole préalable 09a04894a6bd36e74d830acfaa2a0b4e40861404. Même 713 dates éligibles sur 730 MONITOR et même hypothèse d'horloge que le test Cboe précédent. L’opposition de signe marque 238 jours, dont 110 erreurs de TWIN : 46,2 %, bien loin de « inverser systématiquement ». Le plafond parfait (71,646 %) est le résultat fictif de corriger les 110 erreurs et de ne jamais toucher aux autres cas ; il n'est pas une prévision.

| Contrôle, 4 096 tirages | Plafond médian | Part au moins aussi haute que le masque réel |
|---|---:|---:|
| Mois, sens TWIN et fraîcheur identiques | 70,492 % | 7,15 % |
| Mois et taille de groupe de dates par publication identiques | 70,995 % | 20,07 % |

Le deuxième contrôle ne conserve pas le sens de TWIN mais conserve la répétition des mêmes chiffres sur plusieurs dates. En TRAIN, la fréquence d'erreur pondérée dans le masque est de 47,72 % quand TWIN indique baisse (209) et 49,73 % quand il indique hausse (147), sous le seuil déclaré de 55 %. Le routeur garde donc exactement TWIN, **56,403 %**, et ne valide rien. Réserve fermée.
