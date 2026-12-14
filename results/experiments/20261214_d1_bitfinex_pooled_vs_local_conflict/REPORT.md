# J+1 · Voter par créneau change surtout les dates où il reste un conflit

Sur **47 dates** ayant les quatre créneaux, la concaténation donne un conflit terminal qui résiste à un retrait dans **12 cas**, et le vote des quatre signes terminaux dans **24**. Les deux donnent un signe dans sept cas et ne s'y opposent jamais ; il y a 5 dates propres à la concaténation et 17 propres au vote local. À la **première** émission, comparer le pool et les premières émissions locales produit **cinq signes opposés**, contre zéro aux terminaisons. La réduction robustesse/activation change donc le support, et la définition «premier» ajoute une dépendance d'ordre différente du terminal.

Chaque date ne couvre que quatre fois douze minutes, sans reconstruction du reste du jour. Le conflit du flux total des quatre fenêtres donne plus de poids au volume et au nombre, quand le vote local donne un poids par créneau. Aucun label, score ou modification du protocole de collecte. Contrôles de date et d’empreinte sur les bruts lus, et fixtures UTC vérifiées.

`python run.py MANIFEST.json CACHE_DIR` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [UTC](utc_fixtures.json).
