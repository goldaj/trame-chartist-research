# Protocole préenregistré — stabilité de l'ordre des excursions J+1

30 décembre 2026. Suite au lot [excursions contiguës](../20261230_d1_contiguous_excursion_grammar/REPORT.md), ORDER gagne contre LAST en 2019 mais perd en 2020–21. Hypothèse : si les cellules dont le sens prévu change par rapport à LAST ont un avantage stable en TRAIN (deux moitiés chronologiques) et CAL, le filtrage causal réduit la dégradation. Sinon, l'ordre n'apporte pas de signal suffisamment stable.

- Exact même historique BTC Bitstamp 2012–2021, empreinte FNV 8bc16902c74ab2e0, mêmes six origines, cible signe clôture t+1 et mêmes cellules. Réserve 2022–2026 fermée.
- Rejouer LAST, COUNT8, BAG, ORDER et EXC-ORDER, ainsi que témoins ordre inversé et décalé de sept jours. Fit des tables sur TRAIN seul; soutien par classe ≥5 en TRAIN.
- Pour chaque variante ORDER, JOINT, REV et LAG : comparer quatre masques fixes non optimisés : support CAL ≥5 par classe; accord de sens des deux moitiés TRAIN avec le fit complet; accord avec CAL; intersection des trois. Si rejet de cellule, retour LAST. Aucun choix selon le test.
- Publier BA, delta et borne unilatérale bootstrap circulaire 95% par blocs de 30 (1000 tirages), réparations/dommages par classe, support et codes réellement modifiés. Ventiler chaque cellule ORDER/JOINT par demi-TRAIN, CAL et test (effectifs par classe, sens ajusté, réparations et dommages) comme diagnostic rétrospectif, pas comme fit.
- Vérifier 72 BA du parent, invariants d'excursion, préfixes, recomposition par cellule, deux exécutions identiques. Critère : gain robuste sur LAST et COUNT8 sur plusieurs origines et BA ≥60%; sinon aucune promotion. Aucun ajustement ultérieur sur ce lot.
