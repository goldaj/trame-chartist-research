# GRAM · Une impulsion reçue trop tard peut inverser un signe que l’âge seul disait sûr

Sur **243 suites synthétiques et 16 807 affectations de délais**, les bornes par événement reproduisent exactement l’énumération. L’horloge naïve signe 242 suites. Autoriser des délais sur les poids mais supposer toutes les impulsions présentes à la décision certifie 154 signes. Quand les impulsions susceptibles d’arriver après la décision peuvent réellement manquer, il n’en reste que **64** ; dans 78 des 90 signes perdus, le signe opposé est atteignable.

Exemple : impulsions `−1,+1,−1,−1,−1` aux instants 2 à 6. Si l’on suppose tout reçu, masse amortie **[−50,−21]** en seizièmes. Avec retard jusqu’à deux unités et omission des événements reçus après 6, plage **[−50,+3]**. Autre cas avec toutes les impulsions forcément reçues : `+1,0,−1,0,0` passe du signe négatif naïf à une plage qui touche zéro, par le seul déplacement des poids.

Cette borne dépend du délai maximum supposé et n’établit pas l’heure de réception de Bitfinex. Le poids linéaire par événement ne requiert aucun ordre à timestamp égal, contrairement au premier franchissement ; c’est une alternative à examiner séparément, **sans changer le premier pilote ±1 BTC** ni lire les données avant ses seuils. Aucun marché, fit ni score. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
