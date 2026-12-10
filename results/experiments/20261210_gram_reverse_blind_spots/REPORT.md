# GRAM — la signature miroir a des positions aveugles

Une unique paire miroir qui diffère s’annule si et seulement si l’écart de position est un multiple de l’ordre de 3 : **4** modulo 5, **6** modulo 7, **12** modulo 35 et **30** modulo 77. Ainsi, `0111111111111` est une collision de la double règle (5,7) avec une seule paire différente. Sur les fenêtres de 18 minutes, la paire (7,11) ne pourrait pas avoir cet aveuglement positionnel à une seule paire. Elle pourrait toujours avoir plusieurs différences qui se compensent. Ce n’est pas un argument directionnel.

Deux tests identiques, **858** fixtures par module, longueurs 3–24. La règle actuelle peut être auditée en séparant collisions concentrées sur un emplacement aveugle et annulations entre écarts non nuls. Ne pas traiter des coefficients mathématiquement invisibles comme des formes récurrentes. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/b47ddc9abaf1fb9c087ca51bf17b2ea6528cd8ab).
