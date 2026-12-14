# GRAM · Quel garde distingue le consensus d'un cumul suivi d'une attente ?

Pour le quotient binaire du consensus, définir le cumul S des signes (neutre 0). Hypothèse : avant que |S| atteigne 3, chaque fin binaire conserve son propre état initial ; elle peut acquérir l'autre exactement après avoir touché la barrière adverse ±2. À la première atteinte de ±3 au pas k, diagnostiquer un seul veto : si le cumul a précédemment atteint 2 dans le sens opposé, n'émettre jamais sur cette fenêtre ; sinon émettre le signe de S au pas k+1, s'il existe. Ne jamais fixer de sortie avant k+1.

Vérifier sur les 59 049 mots ternaires de 10 pas, comparer protocole binaire complet, cumul ±3 délai simple et cumul avec veto. Rapporter couverture, collisions, exemple à même heure de barrière et pourquoi le veto reste définitif sous tout suffixe. Exposer toute exception, sans changer seuil ni alphabet. Aucun modèle, prix, marché, label, score ou réserve. Verrou GRAM un fil CPU ≤60 s.
