# GRAM · Le seuil de dette doit être gelé à l'ouverture du fragment

Sur 15 625 trajectoires synthétiques de 6 pas, le seuil qui recalcule sans cesse 20 % de la variation rétracte au moins une frontière pour **11 184 trajectoires (71,58 %)**. Parmi 62 500 ajouts de préfixe, 11 368 modifient une frontière déjà émise ; 21 912 frontières sont retirées ou remplacées au total. Un seuil fixe ou un seuil adapté à chaque nouvelle ouverture puis gelé n'en rétracte aucune. Le 20 % calculé sur un bloc complet déjà clos reste valide pour analyser ce bloc à J+1 ; c'est l'émission anticipée qui ne tient pas.

| Variante | Émissions après 6 pas | Chemins encore ouverts |
|---|---:|---:|
| Recalcul sur préfixe | 42 462 | 8 387 |
| Seuil fixe | 37 500 | 9 375 |
| Adaptatif gelé | 54 392 | 9 373 |
| Fenêtres fixes de deux pas | 46 875 | 0 |

Le seuil adaptatif change donc aussi la cadence : il ne faut pas attribuer une éventuelle amélioration à la stabilité seule. Son premier fragment commence à seuil 1, plus sensible que le témoin fixe à seuil 2. Avant tout essai de marché, apparier le budget d'émissions en apprentissage et conserver la durée ouverte. Contrôle structurel uniquement ; pas de prix, de performance BTC ni de réserve.
