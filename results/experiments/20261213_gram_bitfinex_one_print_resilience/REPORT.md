# GRAM · Le signe du volume n'est pas toujours robuste à un échange

Sur les **44 fenêtres valides** des 48 premières tentatives, supprimer une seule exécution bien choisie inverse le signe du volume dans **6 cas (13,6 %)**, dont cinq en 2019, aucun en 2020 et un en 2021. Retirer le dernier échange ne change rien sur 33 fenêtres à dernier horodatage unique ; pourtant quatre de ces 33 sont fragiles à l’effacement d’une autre exécution. Le témoin terminal seul ne mesure donc pas cette forme de fragilité.

Le décompte d’échanges et le volume ont des signes opposés 12 fois ; la majorité des signes par minute et le volume, 9 fois. Les trois jetons ne représentent pas la même propriété ; aucun n'a été testé contre une direction BTC. La grille est petite et ne permet pas de déduire une fréquence de fragilité pour le marché entier. Dans un futur test qualifié, conserver un champ de robustesse distinct de l'orientation, et ne pas traiter le retrait d'un échange comme une latence mesurée.

**Vérification :** équivalence du certificat avec énumération de 5 460 mots, empreintes des archives contrôlées, deux replays identiques. Aucun fit, cible ouverte, prix par cas ou valeur sur la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).
