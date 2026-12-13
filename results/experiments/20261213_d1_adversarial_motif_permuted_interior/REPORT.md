# J+1 · Permuter le milieu change le motif sur 228 jours

Sur les **365** fenêtres 2021, permuter les six signes du milieu conserve les trois premiers, les trois derniers et le nombre total de hausses et de baisses. Contrairement au miroir, ce témoin peut changer la présence du motif robuste :

- **228 jours (62,47 %)** : au moins une permutation modifie la présence d’un motif. 210 jours permettent une suppression, 19 une création, dont un permet les deux.
- **114 jours** : la présence ne change jamais, mais au moins un âge de fermeture change.
- **23 jours** : toutes les permutations conservent aussi les âges.

En moyenne par jour, **11,22 %** des permutations uniques changent la présence. Les 5 539 permutations ne sont pas 5 539 jours indépendants. Ce contrôle permet de séparer présence et âge sans retoucher les bords, contrairement au miroir. Le test ne lit ni directions cibles ni prédictions et ne dit pas si préserver cet ordre aide à prédire. Précontrôle UTC sur trois fixtures. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).