# Identité du gain directionnel d'un raffinement de grammaire

Contrôle méthodologique sans données de marché. [Protocole](PROTOCOL.md) épinglé `e3a1acdb2bf6ac3ec9784b2812f861f56de49a19`. Deux exécutions identiques, 102400 contrôles exacts en arithmétique entière (6400 histogrammes avec deux classes présentes ×16 applications), dont 24108 à gain nul et78292 positifs ; 1744 atteignent le gain maximal de 0,5. Pas de nouveau fit ni de test Lean.

## Démonstration

Soient Y∈{0,1}, un token fin X, et un token grossier Z=f(X), pour la même distribution et support. Posons d(x)=P(X=x|Y=1)−P(X=x|Y=0). Maximiser la balanced accuracy revient à choisir 1 quand d(x)>0 et 0 sinon. En sommant les contributions de classes équilibrées :

BA*(X)=1/2 ∑_x max(P(x|0),P(x|1)) = 1/2 + 1/4 ∑_x |d(x)|.

Pour chaque cellule grossière z, posons A_z=∑_{f(x)=z}max(d(x),0) et B_z=∑_{f(x)=z}max(−d(x),0). La différence :

BA*(X)−BA*(Z)=1/4 ∑_z [A_z+B_z−|A_z−B_z|] = **1/2 ∑_z min(A_z,B_z)**.

La propriété suit de a+b−|a−b|=2min(a,b) pour a,b≥0. Le gain est nul exactement quand dans chaque cellule grossière il n'existe pas à la fois un d positif et un d négatif. La finesse peut améliorer une probabilité ou sa NLL sans changer aucune décision optimale. Un champ constant dans chaque cellule est un raffinement trivial ; il ne crée pas de gain. Un raffinement n'ajoute pas d'information si sa partition est bijective au grossier. En revanche cette expression concerne l'optimum populationnel, pas le score d'un modèle ajusté.

## Conséquences opérationnelles

1. Vérifier la relation déterministe et le support commun des deux alphabets ; si un filtre change les origines, comparer sur leur intersection et rapporter l'effet du filtre séparément. Exemple formule invalide si on compare deux cas parfaits (BA1) à ces cas plus huit observations ambiguës (BA0,6).
2. Calculer le potentiel empirique de raffinement **sur TRAIN**, jamais utiliser le meilleur décodeur TEST comme prévision. Afficher les masses contradictoires A/B par cellule plutôt qu'une simple hausse du nombre de tokens. Une masse minoritaire nulle sur TRAIN signifie seulement qu'on n'observe pas ce potentiel à cet échantillon, pas impossibilité populationnelle.
3. Vérifier support récurrent et répliquer les signes de masses contradictoires sur blocs TRAIN séparés avant fit plus coûteux ; si les deux masses changent de signe avec une faible perturbation de TRAIN, qualifier le risque d'instabilité. La composition de nouvelles sources peut réellement changer ces masses (à vérifier). Le contrôle placebo de cardinalité est impératif quand les cellules sont rares.
4. Si les décisions du candidat et du témoin sont identiques, tout gain de BA doit être exactement nul sur support commun. Séparer NLL de forme/direction, oracle libre, oracle à support et routage causal.

L'identité ne prétend pas résoudre le plafond populationnel. Elle permet de localiser la contribution pertinente pour un modèle à décision binaire et d'éviter de répéter des ajustements qui ne différencient pas la direction dans les données disponibles.

[Code](verify.js) · [Métriques](METRICS.json). Aucun nouveau score de marché ; réserve fermée.