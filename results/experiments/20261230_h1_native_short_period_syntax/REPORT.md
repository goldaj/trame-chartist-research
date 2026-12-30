# H+1 · Syntaxe périodique courte : codes distincts, décisions inchangées

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). Préenregistrement `7952226e5987ac8851d0a11073c47ed5f39b6759` avant calcul. 16 fichiers SHA-256, 148/148 BA parent reproduites, 18 nouveaux scores, 166 scores/rejeux ; 256 nouveaux mots testés, 56/256 comparaisons de périodes changent sous rotation, 364 préfixes. Deux calculs exacts (9,960 s et 9,900 s), SHA-256 de l'agrégat complet `fc97430d2e7244228d25ca7ead6dd7a7e57bf4169cf1f92c3b25bb14fd581eca`.

| Bras | Août–sept. 2019 BA | Nov.–déc. 2019 BA | Basculements vs LAST (deux fenêtres) |
|---|---:|---:|---:|
| LAST | 54,954 % | 57,019 % | — |
| PER-2 | 54,954 % | 57,019 % | 0/0 |
| PER-3 | 54,954 % | 57,019 % | 0/0 |
| PER-CMP | 54,954 % | 57,019 % | 0/0 |
| PER-JOINT | 54,954 % | 57,019 % | 0/0 |
| PER-CMP-ROT | 54,954 % | 57,019 % | 0/0 |
| PER-CMP-LAG7 | 55,025 % | 57,019 % | 1/0 |
| PER-PHASE | 54,954 % | 57,019 % | 0/0 |
| PER-PHASE-ROT | 54,626 % | 54,410 % | 183/184 |
| PER-PHASE-LAG7 | 55,025 % | 57,019 % | 1/0 |

**Les cinq têtes sans témoin (PER-2, PER-3, PER-CMP, PER-JOINT, PER-PHASE) reproduisent exactement LAST dans les deux fenêtres.** Pour PER-CMP, 277/284 codes diffèrent du témoin rotation et 650/690 du retard ; pour PHASE, 960/968 et 1 008/985 respectivement. Cette diversité de codes ne déplace aucune décision des têtes réelles. En comptant tous les témoins, 14/18 vecteurs sont identiques à LAST.

Deux témoins retard (CMP et PHASE) reproduisent le même unique basculement favorable d'août–septembre, déjà présent dans RUN-LAG7, borne appariée nulle. Pas deux réparations nouvelles. PHASE-ROT produit 183 puis 184 changements, tous de classe prédite 0 vers 1 (85R98D, puis 73R111D), BA 54,626 puis 54,410 %, bornes appariées −1,932 et −4,210 points contre LAST. Le témoin dégrade les décisions plutôt que de fournir un nouveau gain. Toutes les cellules vues en MONITOR existaient en TRAIN. 0/18 borne positive LAST, 0/18 LAST+COUNT, 0/18 BA ≥60 %. Aucune promotion.

Conclusion : transfert H+1 négatif, même lorsque le code révèle une structure périodique apparente. La famille ne résout pas la sélection causale entre décisions opposées. Ne pas élargir les périodes ni retuner ce lot ; priorité à une information nouvelle utilisable sur les erreurs des régimes denses et aux tests de transport. Réserve fermée. Aucun prix, poids ou résultat individuel publié.
