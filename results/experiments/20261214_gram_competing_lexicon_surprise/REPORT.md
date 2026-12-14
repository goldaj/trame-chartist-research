# Deux lexiques peuvent se relayer sans cadence fixe

Sur les **4 096 mots binaires exhaustifs**, le découpage compétitif et le passage fixe par blocs de quatre coûtent exactement **2 unités par transition**. Le choix après coup à l'intérieur d'un bloc descend à **1,591 unité** : ce gain sur une source sans régime est artificiel. **49 152** contrôles de préfixe et tous les miroirs passent.

Sur 512 chemins synthétiques à deux régimes alternés, chacun privilégiant soit la répétition soit l’alternance à 80 %, le découpage compétitif coûte **1,752** par transition, contre **1,873** au témoin à blocs fixes (environ **6,4 %** de moins), et réduit le coût sur **503/512** chemins. Ces régimes sont construits pour vérifier que changer de lexique peut avoir un sens, pas pour imiter le BTC. Le choix pour un pas ne change qu’après observation du précédent ; l’avance qui ferme le mot ne vaut donc que pour la prévision suivante. Rejeu `node fixture.cjs`. Aucun prix, aucun score BTC.
