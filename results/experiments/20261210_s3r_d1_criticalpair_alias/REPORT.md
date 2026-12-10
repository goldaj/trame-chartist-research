# D1-851 · CRITICALPAIR-ALIAS

**Deux descripteurs du mot D1-850 sont déterminés par le dernier symbole.** Au moment de fermer le mot, les deux transitions doivent inverser chacune une coordonnée différente (corps ou mèche). Le premier symbole est donc l’opposé du dernier dans les deux coordonnées. Réciproquement, avec des signes tous non nuls, deux extrémités opposées et un milieu distinct des deux extrémités forment exactement le conflit recherché. Le type de la première annulation permet même de reconstruire le symbole du milieu. Cela ne détermine pas les amplitudes continues des bougies.

Vérification exhaustive sur les **729 triplets ternaires** : **8** déclenchent la règle ; la forme directe et la forme réduite sont d’accord partout. Sur **1 826 origines complètes** 2017–21, les **234** fermetures H1 et les **92** fermetures H2 sont identiques en instant et ordre. Zéro fermeture avec signe nul. H1 : 108 annulations A puis B, 126 B puis A ; H2 : 52 et 40.

Deux exécutions CPU déterministes, aucun fit ni nouveau score BTC. Ne pas incrémenter le registre des grammaires distinctes : c’est la même frontière et le même mot discret sous un autre encodage. Pour tester une information supplémentaire, isoler les amplitudes plutôt que réintroduire les signes redondants. Réserve 2022–26 fermée.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/criticalpair_audit_d1_851.py sortie`. [Protocole antérieur](../20261210_s3r_d1_criticalpair/PROTOCOL.md) · [Code](../../../research/token_grammar/criticalpair_audit_d1_851.py) · [Agrégats](metrics.json).
