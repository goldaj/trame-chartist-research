# Relecture étendue 007 — rangs 121–140

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports historiques intégralement relus, blobs conformes. Protocoles ECHO et ECHO24 vérifiés pour confirmer la cohorte historique commune à DR8. Les sources anciennes ne sont pas requalifiées : aucune métrique reproduite, pas de données brutes ni d'ouverture de réserve.

- 121. [20261206_s3r_exotic_cushion](../../../results/experiments/20261206_s3r_exotic_cushion/REPORT.md) : Choc, âge et récupération : garder le cumul post-choc et inverser son trajet isole l'ordre ; gain net non attribué.
- 122. [20261206_s3r_exotic_dayshift](../../../results/experiments/20261206_s3r_exotic_dayshift/REPORT.md) : Rythmes civils New York/Londres, témoins UTC/décalage, ne dépassent pas CUT ; horaires civils ≠ ouverture institutionnelle.
- 123. [20261206_s3r_exotic_decay](../../../results/experiments/20261206_s3r_exotic_decay/REPORT.md) : Décroissance des poids TRAIN comparée à inversion conservant masse et taille effective, troncature appariée ; pas de gain.
- 124. [20261206_s3r_exotic_diedre](../../../results/experiments/20261206_s3r_exotic_diedre/REPORT.md) : Action non commutative sur le cercle : ordre distingué dans la fixture, sans avance sur inversion passée ; non-commutativité ≠ signal.
- 125. [20261206_s3r_exotic_doublemark](../../../results/experiments/20261206_s3r_exotic_doublemark/REPORT.md) : Supervision mixte Bitstamp/Binance à poids total un, contrôle prévalence mensuelle et permutation interne ; ne réétiquette pas DEV, pas de gain attribué.
- 126. [20261206_s3r_exotic_dr8](../../../results/experiments/20261206_s3r_exotic_dr8/REPORT.md) : Âge du dernier choc ne change aucune décision par table de seuil TRAIN, Brier dégradé : ancêtre direct des certificats de quotient récents.
- 127. [20261206_s3r_exotic_driftgrid](../../../results/experiments/20261206_s3r_exotic_driftgrid/REPORT.md) : Droite de tendance causale et écart à la droite n'améliorent ni CUT ni témoin endpoint.
- 128. [20261206_s3r_exotic_duel](../../../results/experiments/20261206_s3r_exotic_duel/REPORT.md) : Dominance de portions disjointes : apparier l'avance des trajets au lieu de leurs distributions n'ajoute pas d'avantage robuste.
- 129. [20261206_s3r_exotic_echo](../../../results/experiments/20261206_s3r_exotic_echo/REPORT.md) : Résidus AR hors pli chronologique avec chauffe commune et embargo ; gain vs rendements bruts mais pas ORBIT seul ni filtre inversé.
- 130. [20261206_s3r_exotic_echo24](../../../results/experiments/20261206_s3r_exotic_echo24/REPORT.md) : Voisins à même heure : réponses résolues strictement avant origine, témoin demi-journée ; haute couverture, pas de valeur additionnelle.
- 131. [20261206_s3r_exotic_eclipse](../../../results/experiments/20261206_s3r_exotic_eclipse/REPORT.md) : Apparier les phases de deux heures normalisées séparément, rotations conservant formes ; aucune attribution à ordre exact.
- 132. [20261206_s3r_exotic_ember](../../../results/experiments/20261206_s3r_exotic_ember/REPORT.md) : Ratio de récupération du choc inférieur à somme signée post-choc ; la somme était témoin non préinscrit contre PIVOT.
- 133. [20261206_s3r_exotic_enamel](../../../results/experiments/20261206_s3r_exotic_enamel/REPORT.md) : Largeur réellement distincte 128 champs n'empêche pas dégradation, nombre de champs ≠ information prédictive ; grille position différente du contrôle LOOM.
- 134. [20261206_s3r_exotic_estuary](../../../results/experiments/20261206_s3r_exotic_estuary/REPORT.md) : Translations/déformations de quantiles comparées à intercalage et mélange conservant multiensemble ; ne se transporte pas.
- 135. [20261206_s3r_exotic_ethlead](../../../results/experiments/20261206_s3r_exotic_ethlead/REPORT.md) : Force relative ETH/BTC D1 utilisée horairement avec délai et fallback CUT ; pas de gain face à ancienneté ou BTC seul.
- 136. [20261206_s3r_exotic_facet](../../../results/experiments/20261206_s3r_exotic_facet/REPORT.md) : Projection locale pente terminale : témoins horizontal/retardé aussi bons, ne pas retuner.
- 137. [20261206_s3r_exotic_fan](../../../results/experiments/20261206_s3r_exotic_fan/REPORT.md) : Rayons de support = extrema de rendements moyens sur horizons ; contact distinct des extrêmes mais score non amélioré.
- 138. [20261206_s3r_exotic_fearlag](../../../results/experiments/20261206_s3r_exotic_fearlag/REPORT.md) : VIX retardé et témoin amplitude BTC ; délai conservateur ne démontre pas millésime ni première réception.
- 139. [20261206_s3r_exotic_fiber](../../../results/experiments/20261206_s3r_exotic_fiber/REPORT.md) : ACP par familles vs groupes permutés et globale : variance reconstruite n'est pas information directionnelle ; témoin frugal supérieur.
- 140. [20261206_s3r_exotic_fold](../../../results/experiments/20261206_s3r_exotic_fold/REPORT.md) : Atténuation chocs répétés : âge non décroissant dans fenêtres emboîtées rend témoin âge croissant dégénéré et exact CUT ; contrôle uniforme reste distinct.

## Patterns utiles

- DR8 avait déjà montré que l'âge ne change aucune décision. FOLD révèle qu'un contrôle peut être dégénéré par construction (âge monotone de fenêtres emboîtées). Les certificats de support complet et d'invariance doivent précéder le test de performance.
- ECHO et ECHO24 séparent proprement la chronologie de la réponse, mais la disponibilité ne rend pas les résidus ou les analogues informatifs. DECAY montre l'intérêt des témoins à masse et taille effective appariées.
- ENAMEL et FIBER dissocient richesse, rang effectif et réponse directionnelle. DIEDRE et FAN identifient de véritables différences de représentation sans signal additionnel.
- DOUBLEMARK est un antécédent de la supervision par marques ; source Binance historique mentionnée, aucune nouvelle utilisation. ETHLEAD et FEARLAG ne résolvent ni le transfert ni le millésime de publication.
