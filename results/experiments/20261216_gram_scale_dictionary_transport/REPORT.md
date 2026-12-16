# GRAM — Transférer un dictionnaire de tokens après un changement d'échelle

**Résultat synthétique uniquement.** Dans une chaîne dont la règle relative ne change pas, réutiliser les transitions antérieures améliore le démarrage. Si le nouveau régime inverse la règle, le même transfert fait bien pire que d'apprendre de zéro. Aucun score de marché ; réserve non ouverte.

| Fixture et fenêtre | Dictionnaire local en ligne, exact | Transfert en ligne, exact | Brier local / transfert |
|---|---:|---:|---:|
| Stable, 32 premiers pas | 67.71 % | 79.17 % | 0.5135 / 0.3637 |
| Stable, test entier | 77.21 % | 77.60 % | 0.3917 / 0.3822 |
| Indépendante, test entier | 27.08 % | 25.36 % | 0.7585 / 0.9232 |
| Inversion, 32 premiers pas | 59.38 % | 9.38 % | 0.5921 / 1.2880 |
| Inversion, test entier | 77.38 % | 12.37 % | 0.3900 / 0.8671 |

L'horloge retardée ne touche qu'un cas par graine (au changement d'échelle) et affecte le décodeur seulement ; le symbole réel est interprété selon l'échelle correcte après notation. Le transfert stable garde la même précision exacte figé ou en ligne ; le Brier baisse de 0,38341 à 0,38219, pas une preuve d'avantage sur le sens. Avec inversion, accumuler les anciennes observations sans décote empêche une correction rapide.

**Suite falsifiable :** essayer deux mémoires, une transportée et l'autre remise à zéro, et choisir entre elles par leur perte passée au moment de la clôture. Sur données réelles, utiliser une échelle observable et une cible physique commune ; un meilleur score de tokens relatifs seul ne suffit pas. Le mécanisme de cette fixture est discret, connu et parfaitement décodable, contrairement aux marchés.

[Protocole avant calcul](PROTOCOL.md) · [Code autonome](check.js) · [Résultats détaillés](results.json). Rejeu : `node check.js`.
