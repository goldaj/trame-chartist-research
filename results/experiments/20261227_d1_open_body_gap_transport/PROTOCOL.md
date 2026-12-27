# Préenregistrement : transport J+1 de la décomposition ouverture/corps

Suite du lot H+1 `20261227_h1_open_body_gap_decomposition`, pas une famille nouvelle. Le signe close-to-close peut être décomposé entre l'écart de raccord des bougies (ouverture courante / précédente clôture) et le corps courant (clôture / ouverture). On teste si le détail change le prochain signe quotidien, sans inférer un mécanisme causal de microstructure ou un ordre intrabougie.

Source CSV Bitstamp D1 épinglé `17f987a290a2470940c07cc83e5f6fa05072f56a`, blob `a8f2da91cb00fce75117ba5bf000384f240abd56`, seules lignes 1–3654, FNV64 `8bc16902c74ab2e0`, 2012–2021. Aucun prix individuel publié. Attribution et droits amont conservés.

- Cible : clôture suivante strictement supérieure à la clôture actuelle, égalité non-up. Origines identiques au lot surprise J+1 (warmup 373 variations), six TEST 2015,16,17,18,19,2020–21, TRAIN cumulatif jusqu'à veille du TEST. Toutes les valeurs disponibles à la clôture actuelle.
- Sept bras : LAST (2), BODY (3), GAP (3), LAST+BODY (6), LAST+GAP (6), LAST+BODY+GAP (18), LAST+DOM (6 : |gap|>|body|, égalité exacte, sinon |body|>|gap|, log ratios). Signes ternaires −/0/+ ; signe LAST binaire pour contrôle. L'égalité de magnitude DOM utilise tolérance 1e-12 pour arrondi. Pas d'optimisation.
- Vraisemblances de classe KT +0,5 sur alphabet fixe, égalité non-up; BA, bascules/réparations/dommages, bootstrap apparié circulaire 1000 blocs de 30 jours, xorshift32 graine 20261227+année TEST. 42 ajustements, deux rejeux exacts, budget un thread 60s.
- Fixture : triplets de prix intégraux 1–12, identité log(close/prev)=log(open/prev)+log(close/open), signes invariants sous changement d'unité, le corps ne dépend pas du précédent close. Origines communes, aucune estimation sur TEST.
- Promotion seulement si gain apparié contre LAST borne >0 reproductible, puis test indépendant intact 60 % borne ≥60 %. Aucun accès à réserve 2022–26 ; TWIN 56,317% descriptif non apparié.