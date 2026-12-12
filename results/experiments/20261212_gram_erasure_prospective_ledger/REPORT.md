# Journal prospectif : prouver qu’un résultat n’a pas été réécrit

[Protocole](PROTOCOL.md) · [Code](check.py) · `python check.py`. Prototype de journal à une entrée par origine UTC ; « prévision » et « manque » existent tous deux. Une empreinte salée et l’empreinte précédente engagent chaque entrée, le modèle, l’entrée et la règle d’heure limite. Les labels sont refusés. Les poids, prévisions, cours et sels restent privés ; un ancrage public éventuel ne contiendrait que des empreintes.

Sur trois entrées synthétiques, **8 altérations** sont rejetées : mauvais sel, trou, doublon, suppression de suffixe, modification de probabilité, label ajouté, décision tardive, délai changé. Un faux reçu et un reçu hors délai sont refusés. L’ordre de sérialisation des clés ne modifie pas l’empreinte.

**Limite importante :** ce journal n’atteste pas seul quand une prévision existait. En observation réelle, il faut authentifier l’heure du reçu d’un service externe et vérifier qu’il contient l’empreinte attendue ; une date locale, même hachée, ne suffit pas. Aucun ancrage de production, prévision publiée, résultat de marché ou accès à la réserve dans ce test.