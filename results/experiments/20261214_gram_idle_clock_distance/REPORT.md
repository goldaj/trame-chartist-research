# GRAM · Comprimer les silences peut effacer la contrainte de durée

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Énumération exacte des 6 561 mots de huit gestes. Même alternance de trois impulsions consécutives, âge mesuré soit en temps physique, soit en nombre d’impulsions.

| Horloge | Fermetures |
|---|---:|
| Âge physique au plus 3 | 2 850 |
| Âge en impulsions au plus 3 | 3 368 |
| Sans limite d’âge | 3 368 |

L’âge en impulsions égale exactement l’absence de limite : trois impulsions consécutives sont toujours espacées de deux sur cette horloge. Par rapport à la fenêtre physique, 518 mots ferment uniquement quand on compresse et 142 ferment plus tôt ; 2 708 ont le même front. Exemple : `[-1,-1,-1,-1,0,0,+1,-1]` ne ferme qu’en comprimant les deux silences, car la première et la dernière impulsion utiles sont à quatre unités physiques. Vérification du premier préfixe réussie.

Pour un test BTC, conserver les deux âges dans le token et contraindre explicitement celui qui correspond au phénomène testé. Un zéro **observé** n’est pas un cours manquant ; aucune conclusion de marché ici. `python check.py`.
