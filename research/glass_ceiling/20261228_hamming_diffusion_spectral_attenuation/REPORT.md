# Atténuation spectrale exacte de la diffusion Hamming

Protocole `5d951ff92311be6c40e44b0edd9e64fbdb01a204`, 768 scénarios et 48 960 égalités exactes BigInt. Pour un bit, la matrice normalisée \(K=(1+\lambda)^{-1}\begin{pmatrix}1&\lambda\\\lambda&1\end{pmatrix}\) a vecteurs propres (1,1) et (1,−1), valeurs 1 et ρ=(1−λ)/(1+λ). Sur d bits le produit tensoriel K commute avec la base Walsh : tout terme indexé par un sous-ensemble S est multiplié par ρ^{|S|}. Si un bit est verrouillé, identité sur cet axe, degré effectif |S sans bit|. La somme des masses (coefficient constant) est conservée. En entiers λ=p/q, le noyau non normalisé a facteurs q±p; la vérification évite toute approximation flottante.

| Degré effectif | λ=.25 (% de coefficient conservé) | λ=.5 (%) |
|---|---:|---:|
| 0 | 100.000000 | 100.000000 |
| 1 | 60.000000 | 33.333333 |
| 2 | 36.000000 | 11.111111 |
| 4 | 12.960000 | 1.234568 |
| 8 | 1.679616 | 0.015242 |
| 12 | 0.217678 | 0.000188 |

Conséquence : la diffusion conserve formellement les interactions, mais leur amplitude est fortement atténuée : au degré8, λ=.25 conserve 1,679616%, λ=.5 seulement 0,015242%; au degré12, 0,217678% / 0,000188%. Elle corrige les cellules rares en imposant une régularité qui privilégie les interactions faibles degrés. Le verrou préserve le dernier signe et les termes qui l'incluent ne payent pas le facteur de cet axe. Cette identité concerne les densités par classe (et leur différence linéaire), pas les log-odds ou la BA après seuil ; ne pas en conclure que les termes de haut degré sont utiles ou que la diffusion explique causalement l'échec sur marché. **Meilleure calibration peut refléter régularisation plutôt qu'une découverte de relation.** Aucun fit, donnée marché ou choix de λ d'après résultats. Reproduction `node run.js`.