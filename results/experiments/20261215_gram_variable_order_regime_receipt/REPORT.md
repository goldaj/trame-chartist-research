# GRAM — Une grammaire dynamique ne vaut que si l’état arrive à temps

Fixture générée avec trois régimes qui déterminent par construction comment lire les deux derniers tokens. **86 016 prévisions** après amorce, 48 suites indépendantes, mêmes réponses pour tous les bras.

| Information à la prévision | Token exact | Perte logarithmique |
|---|---:|---:|
| Aucun régime | 67,67 % | 0,61024 |
| Régime du bloc réellement reçu à l’ouverture | **79,87 %** | **0,50851** |
| Même annonce, reçue un bloc plus tard | 67,73 % | 0,61307 |
| Règle génératrice et probabilité connues (oracle) | 79,99 % | 0,50056 |

La tête entraînée ne reçoit pas la règle génératrice : elle apprend séparément les transitions avec les vraies réponses après notation. À annonces reçues immédiatement, les quatre lots indépendants (12 suites) donnent 79,55–79,99 %. Le témoin retardé a le même nombre de cellules par état, mais annule le gain, et le suffixe altéré ne change aucune prévision précédente.

L’expérience a été construite pour contenir un signal de régime. Elle illustre pourquoi un capteur de changement **réellement disponible** et un témoin du même capteur retardé valent davantage qu’un meilleur oracle seul. Elle ne montre ni signal BTC ni précision directionnelle sur une série de marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
