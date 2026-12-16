# GRAM — Sceller un vote tôt sans l’inventer quand un reçu manque
Le symbole final est le signe de dix votes. Même avant le dixième, il peut être scellé si aucun vote encore inconnu ne peut changer ce signe. Test exhaustif sur **59 049** séquences de votes −1/0/+1.

- **Sans perte**, 28,26 % des symboles sont déjà certains au huitième pas, avec **zéro erreur de scellement**. Le signe naïf du préfixe à huit pas se trompe dans 24,23 % des cas. Le gain moyen, en comptant aussi ceux qui attendent, est **0,95 pas**.
- **Si le quatrième reçu manque**, conserver sa possibilité de valoir −1, 0 ou +1 : 10,33 % des symboles restent certifiables au huitième pas, et 54,51 % au dixième, toujours sans fausse certification. Déclarer ce vote nul aurait scellé un résultat faux sur **12 092 chemins (20,48 %)**.
- Exemple : une somme observée de 0 au dixième pas et un vote non reçu ne donnent pas un symbole neutre ; les trois signes restent possibles. Le neutre exige un résultat réellement identifié.

Cette frontière peut publier **un token connu** plus tôt, pas **prédire le prochain**. Borne valable parce qu’ici on connaît à l’avance le nombre de votes et l’alphabet. En temps de marché, une bougie absente ou un flux non reçu doit rester masqué ; ce test ne suppose rien sur leurs directions. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
