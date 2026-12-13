# GRAM · Le témoin causal de durée doit être vérifié hors de son régime d’apprentissage

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`. 65 536 mots binaires de 16 lettres. Le témoin n'utilise que le temps écoulé et la longueur qui vient de se fermer ; ses 11 états sont appris sous loi i.i.d. Une propagation séquentielle des choix remplace tout appariement fondé sur la fin d'une fenêtre.

| Monde du parseur réel | Nombre moyen de fermetures | Fragments ouverts | Écart de la loi jointe au témoin causal | Écart au témoin fixe |
|---|---:|---:|---:|---:|
| i.i.d. TRAIN | 5,087 | 26,07 % | 1,80 % | 100 % |
| Markov persistant 0,75 | 5,368 | 22,19 % | 20,20 % | 100 % |
| Témoin causal (figé) | 5,087 | 26,07 % | — | — |

L'écart est la distance de variation totale sur (nombre de fermetures, âge ouvert). Même en TRAIN, les deux marges exactes ne rendent pas toute la loi jointe identique. Pour un essai marché, vérifier les écarts du témoin sur chaque pli, sans regarder la direction future ni retoucher ses paramètres sur les cibles de test. Un écart hors TRAIN renseigne sur la qualité du contrôle avant de renseigner sur le langage. Témoin fixe de 2 lettres, huit fermetures certaines, utilisé uniquement comme repère naïf. Fixture, pas de performance ni réserve.