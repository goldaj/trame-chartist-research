# VALID · Un placebo global peut confondre deux compétences du routeur

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Dans la fixture, les deux régimes offrent 70 % et 30 % de réparations potentielles. Choisir le premier sans savoir classer ses cas suffit à effectuer **56 réparations pour 80 bascules** et à passer de 50 % à 55,33 % de BA. Ce gain est synthétique et vise à illustrer ce que teste le placebo.

| Question posée au témoin à effort égal | Réparations attendues | Probabilité exacte d’au moins 56 réparations |
|---|---:|---:|
| La sélection globale est-elle meilleure qu’aléatoire ? Signe préservé | 40 | 0,00463 % |
| Le routeur classe-t-il mieux *dans* le régime ? Régime + signe préservés | 56 | 56,40 % |

Le contrôle positif qui répare 70/80 cas est bien détecté même par le placebo conditionnel (queue 0,000556 %). Le placebo global n’est pas faux : il crédite la sélection du régime ; ce serait lui faire dire trop que d’y lire du pouvoir de classement à l’heure ou au jour près. Dans TRAME, publier les deux, avec bascule gelée et régimes observables à l’origine, puis vérifier la stabilité chronologique du gain de régime et du gain résiduel. Cette loi exacte décrit uniquement la fixture indépendante ; le témoin réel doit respecter les blocs temporels et les poids BA.

Rejeu `node check.cjs`. Aucun prix, modèle ni accès à la réserve.
