# GRAM — Un rendement sur 72 h peut contredire ses dernières 24 h

[Protocole](PROTOCOL.md) a0a45fb. `python check.py`, fractions exactes sans données. Exemple : 100 à la première clôture, 80 au début du dernier jour, 88 à la clôture suivante. Le rendement du dernier jour est +10 %, le rendement de clôture à clôture −12 %. Le terme ancien 0,8 et le terme récent 1,1 se recomposent en 0,88. Dans le bloc 24 h ou plus court, le premier facteur est théoriquement neutre par identité, **pas** une valeur imputée à un marché fermé.

Les contrôles rejettent le dernier intervalle non encore admissible et une heure manquante, conservent le mot sous changement d'échelle et ignorent le futur. Ce témoin PAXG peut distinguer cadence et durée lorsqu'une vraie série GLD devient admissible ; ses sous-intervalles sont calculables sur le marché continu uniquement. Aucun prix réel ou prédiction, réserve fermée.
