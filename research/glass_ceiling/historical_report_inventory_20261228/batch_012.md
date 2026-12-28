# Relecture étendue 012 — rangs 221–240

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 19 historiques de marché et une qualification ADS sans prix ni millésime. Aucun score ancien reproduit, ni acquisition ni réserve.

- 221. [20261206_s3r_exotic_tail](../../../results/experiments/20261206_s3r_exotic_tail/REPORT.md) : Quatre champs terminal prix/volume restaurent une partie du score censuré uniquement à la clôture ; ne constituent pas une prévision cinq minutes plus tôt ni gain sur CUT.
- 222. [20261206_s3r_exotic_takerflow_h1](../../../results/experiments/20261206_s3r_exotic_takerflow_h1/REPORT.md) : Flux initiateur Binance retardé et proxy corps comparés à CUT ; pas de gain, source Binance historique mentionnée sans nouvelle utilisation.
- 223. [20261206_s3r_exotic_talon](../../../results/experiments/20261206_s3r_exotic_talon/REPORT.md) : Âge/ordre des extrêmes M1, égalité dans même minute sans ordre ; témoins OHLC O/C et positions tournées, pas gain.
- 224. [20261206_s3r_exotic_tau](../../../results/experiments/20261206_s3r_exotic_tau/REPORT.md) : Trois horloges temps physique/variation/volume, toutes après clôture, pas de différence attribuée.
- 225. [20261206_s3r_exotic_terminalvol](../../../results/experiments/20261206_s3r_exotic_terminalvol/REPORT.md) : Activité terminale signée vs non signée et décalée ; pas avantage, témoin non signé ponctuel sans validation.
- 226. [20261206_s3r_exotic_terrace](../../../results/experiments/20261206_s3r_exotic_terrace/REPORT.md) : Masse fractionnelle des intervalles haut/bas sur bandes, recentrage/réflexion conservant largeur et volume meilleurs ; pas attribution aux vraies mèches.
- 227. [20261206_s3r_exotic_tessera](../../../results/experiments/20261206_s3r_exotic_tessera/REPORT.md) : Lettres marginales et interactions, marges par classe préservées mais paires réassociées, double compte possible du socle ; pas de gain.
- 228. [20261206_s3r_exotic_tesseract](../../../results/experiments/20261206_s3r_exotic_tesseract/REPORT.md) : Vocabulaire nominal 4096 vs support occupé faible, couverture d'évaluation néanmoins importante ; table ne bat pas continu. Témoin labels décalés non null aléatoire.
- 229. [20261206_s3r_exotic_thinwick](../../../results/experiments/20261206_s3r_exotic_thinwick/REPORT.md) : Mèches par régime volume et témoin volume retourné ; aucune attribution.
- 230. [20261206_s3r_exotic_tide](../../../results/experiments/20261206_s3r_exotic_tide/REPORT.md) : Régimes longs et horloge UTC : combinaison additive plus simple, décalage mois pair conserve structure hebdomadaire, témoin imparfait.
- 231. [20261206_s3r_exotic_tidecheck](../../../results/experiments/20261206_s3r_exotic_tidecheck/REPORT.md) : Horloge UTC delta annuel positif cinq plis mais historique choisi ; intervalle rétrospectif non corrigé, pas validation indépendante.
- 232. [20261206_s3r_exotic_trimetre](../../../results/experiments/20261206_s3r_exotic_trimetre/REPORT.md) : Asymétrie retards Bitstamp/Binance sans assimiler USD/USDT niveaux, repli commun ; pas gain. Source Binance historique, aucune nouvelle réutilisation.
- 233. [20261206_s3r_exotic_tuplet](../../../results/experiments/20261206_s3r_exotic_tuplet/REPORT.md) : Surprise du signe final déjà observé, exclu de ses propres compteurs, témoin un symbole/décalage, pas gain.
- 234. [20261206_s3r_exotic_turnstile](../../../results/experiments/20261206_s3r_exotic_turnstile/REPORT.md) : Activité horaire relative hebdomadaire, témoin retard6h et notionnel ; non attribuable.
- 235. [20261206_s3r_exotic_volseason](../../../results/experiments/20261206_s3r_exotic_volseason/REPORT.md) : Volume conditionné au sens de déplacement, pas flux agresseur ; poids égaux/retournés et aucune exclusion, pas gain.
- 236. [20261206_s3r_exotic_wake](../../../results/experiments/20261206_s3r_exotic_wake/REPORT.md) : Aire signée prix-volume distingue ordre synthétique, même score agrégé ≠ décisions identiques et pénalité des amplitudes différente.
- 237. [20261206_s3r_exotic_walsh](../../../results/experiments/20261206_s3r_exotic_walsh/REPORT.md) : Walsh reconstructible des signes minute moins bon que frugal/proportions ; reconstruction ne garantit pas direction.
- 238. [20261206_s3r_exotic_weave](../../../results/experiments/20261206_s3r_exotic_weave/REPORT.md) : MLP à budgets/graines/lots identiques au sein de chaque taille, copies d'ORBIT et cordes, dimension informative différente malgré paramètres nominaux, pas gain.
- 239. [20261206_s3r_exotic_wick](../../../results/experiments/20261206_s3r_exotic_wick/REPORT.md) : Vraies mèches vs pseudo-mèches et rotation, petit effet local non attribuable face aux deux témoins.
- 240. [20261207_s3r_d1_adsrange](../../../results/experiments/20261207_s3r_d1_adsrange/REPORT.md) : Qualification ADS : requête préfixe ZIP seule, archive entière hors budget ; aucun millésime isolé/qualifié et aucune donnée BTC. Ne pas relancer l'archive.

## Patterns utiles

- TESSERACT est un contre-exemple particulièrement utile à l'hypothèse « seulement plus de données » : support nominal peu occupé mais couverture de SCORE élevée, et échec directionnel. TESSERA préservait déjà les marges par classe dans un placebo d'interactions ; attention au double compte des champs du modèle de base.
- TAIL/CENSOR fait la différence entre restauration de données réellement arrivées à la clôture et prédiction anticipée. TALON/WICK/TERRACE distinguent extrêmes réels, leurs positions et pseudo-intervalles. Les contrôles contrefactuels ne sont pas des cotations.
- TIDE-CHECK qualifie honnêtement les intervalles rétrospectifs après repérage de l'horloge. TAU et TURNSTILE ne confirment pas les horloges adaptatives ; WAKE arbitre mêmes scores agrégés et décisions. WALSH/WEAVE distinguent reconstruction et budget effectif de signal.
- TRIMETRE/TAKERFLOW utilisent une chaîne Binance historique ; aucune réutilisation. ADSRANGE est un ancien contrôle de budget, pas une invitation à relancer une archive volumineuse.
