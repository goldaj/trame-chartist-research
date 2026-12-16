# GRAM — Un marqueur de réinitialisation évite de fabriquer une révision
Sur **330 suites synthétiques** de trois éditions, un token quotidien net ne distingue pas un retournement interne d'une seule révision. Ajouter la date du changement de trimestre aux signes journaliers réduit l'ambiguïté, sans l'éliminer.

| Signature | Codes | Cas avec étiquette ambiguë |
|---|---:|---:|
| Signe net | 3 | 330 |
| Signes par jour | 9 | 330 |
| Signes par jour + jour de changement de trimestre | 27 | 90 |
| Signes ordonnés édition par édition + marqueur de réinitialisation | 15 | 0 |

Par exemple, deux révisions −2 puis +1 et deux révisions −2 puis −2 donnent la même direction journalière si elles tombent ensemble, mais seule la première suite retourne son signe. Permuter les deux révisions dans une même journée n'affecte jamais le signe total, mais change le mot dans **48 des 75 permutations** vérifiées. Une translation commune des niveaux ne change aucun code.

Conséquence : garder ordre, périmètre et âge d'édition dans les tokens macro, et traiter un changement de trimestre comme une réinitialisation plutôt que comme un choc. Les 15 codes reconstruisent ces deux propriétés par construction ; cela ne prédit rien. Pour les sources sans ordre attesté, ne pas inventer l'ordre à partir de valeurs révisées. Aucune réserve ni score de marché.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Comptes et exemples](results.json).
