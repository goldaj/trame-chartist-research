# Préenregistrement : quotient combinatoire du spectre binaire

Diagnostic mathématique de la représentation récente des signes par horizons passés. Pour un mot binaire de longueur n : s premier signe, B nombre de 1, K nombre de changements, r longueur de la première plage constante. Le modèle JOINT a utilisé (s,K,r) et un alphabet nominal 2n². Vérifier les états légaux et leurs multiplicités sous un mot uniforme, pas une fréquence de marché. Ajouter B n'est pas ajouter n nouveaux labels.

- Si r=n, K=0 et B=s·n ; sinon 1≤K≤n−r. Après la première plage de longueur r, il reste K plages positives alternées, commençant par 1−s. Nombre de compositions du reste dans K plages = C(n−r−1,K−1). Pour la composition conjointe avec B, les durées des plages de 1 se composent séparément de celles de 0, avec masses B−sr et n−r−(B−sr). Convention comp(0,0)=1, comp(a,0)=0 si a≠0, comp(a,k)=C(a−1,k−1) si k>0. 
- Contrôler formules par énumération exacte de tous les mots n=2..12. Rapporter états nominaux/légaux, masse et diversité des multiplicités ; distinguer prior uniforme états et uniforme mots, ne pas tirer conclusion de gain directionnel. 
- Tout mot de comparaisons d'horizons peut être réalisé avec des clôtures antérieures choisies au-dessus/en-dessous de la courante ; cela ne prescrit aucune probabilité. Aucune donnée marché, ni fit, sans source externe, budget JS <60s, réserve fermée.
