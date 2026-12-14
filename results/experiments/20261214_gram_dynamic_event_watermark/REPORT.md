# Un token a une frontière et une heure de disponibilité

Sur 7 776 flux synthétiques, les 54 432 instantanés reproduisent exactement le rejeu du préfixe contigu connu, sans réviser de token. Le seuil dynamique modifie les frontières pour **25 %** des flux par rapport au seuil fixe. Le passage 2↔3 est décidé au token précédent, jamais après examen du suivant.

- 12 636 tokens : 22,22 % disponibles à la frontière, 44,44 % un tick après, 33,33 % deux ticks après.
- Marquer systématiquement le token comme observable à la frontière anticiperait **77,78 %** des émissions de cette fixture.
- Attendre uniformément deux ticks est sûr sous le contrat annoncé mais retarde inutilement **66,67 %** des tokens.

Reproduction : `node fixture.cjs`. Une frontière logique de l’événement ne doit pas servir d’heure de prévision. Le prototype demande un flux dense dont les trous sont identifiables. Au marché, il faut en plus un numéro de séquence fiable ou une garantie de complétude, plus une horloge de réception qualifiée. Pas de score H+1/J+1 ni de test marché ; les fréquences synthétiques ne sont pas estimations de latence réelle.
