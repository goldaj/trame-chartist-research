# H1-376 HEIGHTLOCK — le halving en hauteur, pas en date future

[Protocole](../../../research/s3r_exotic/PROTOCOL_376_HEIGHTLOCK.md) · [Code](../../../research/token_grammar/heightlock_h1.py) · [Mesures](metrics.json)

L'appel borné à la route d'en-têtes par plage a reçu **HTTP 404**. Aucune reprise et aucun en-tête validé dans ce cycle. Une réponse de route ne prouve rien sur l'existence des blocs. Le contrôle arithmétique, fondé sur l'[intervalle de Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/master/src/kernel/chainparams.cpp), passe : phase **209 999** à la hauteur 629 999, **0** à 630 000, sans date future. L'en-tête horodaté et sa réception restent deux faits distincts.

Prochaine qualification : une route de pagination standard, bornée et préenregistrée indépendamment ; la hauteur observée et l'heure conservatrice doivent être qualifiées avant d'entraîner. Deux relectures identiques de la réponse, aucun prix, fit, ordre ou réserve. Une seule transition de l'intervalle de halving sur le corpus 2017–21 : pas de conclusion autonome sur un effet de cycle.
