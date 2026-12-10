# VALID · PERSPECTRUM : 44 états suffisent à reproduire la frontière

Six lecteurs gloutons à quatre positions chacun représentent au plus 4 096 états. **53 sont accessibles**, puis **44** restent après fusion des états que toute suite future fait accepter ou refuser de la même façon.

On part de la distinction fermé / ouvert, puis on sépare les états dont une lettre mène à des classes différentes. Le raffinement donne 2, 5, 14, 26, 35, 41 puis 44 classes, et se stabilise. Les transitions du quotient correspondent à celles du graphe original dans toutes les classes. Sur **59 049** fenêtres à dix lettres, aucune différence d’instant de fermeture. Les 44 états minimisent le langage non borné ; le plafond du test marché reste un compteur externe.

La table garantit la décision de fermeture, pas la restitution des six âges de fin qui composent le contenu du mot. Si ces champs sont conservés dans le modèle, leurs compteurs doivent rester distincts. Aucun marché, fit ni changement de score. Deux lectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_perspectrum_dfa.py`.
