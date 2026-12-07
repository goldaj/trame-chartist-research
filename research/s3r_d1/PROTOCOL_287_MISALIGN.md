# D1-287 MISALIGN — positions à 6 h / 24 h / 7 j

Transposition gelée H1-367 : bandes roulantes calculées sur 6, 24 et 168 bougies H1 closes de Bitstamp, alignées à l'origine. Position de la dernière clôture dans chaque fourchette, mise à échelle −1…1, zéro à plat. Deux champs de désaccord signés exacts de H1-367 sur paires (6h,24h) et (24h,168h). Bras TWIN, échelles seules, concaténation simple, concaténation avec désaccords, et contrôle où seule la grande échelle de chaque désaccord est retardée de 168 heures. Exiger 336 H1 continues pour cohorte appariée, ne jamais inclure une heure ouverte. Fixtures source H1-367 et coupure concrète sur 336h.

TWIN sur 1 826 origines pré-2022, fit résiduel mensuel Ridge avec 20 jours d'embargo et min 90 origines TRAIN, TWIN exact ailleurs. BA, Brier et bootstrap mensuel 2 000, gain retenu seulement si borne corrigée >0 contre les six contrôles. Deux relectures CPU, aucun prix ou résultat par origine publié et aucune réserve, ni action de marché.
