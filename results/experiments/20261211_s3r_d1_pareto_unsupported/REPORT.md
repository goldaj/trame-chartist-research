# D1-1053 — Premier point de Pareto non soutenu

Précontrôle UTC et deux relectures identiques. **Une clôture sur 1 826 origines**, à profondeur 1/3. Seulement trois clôtures en TRAIN 2013–16 et cinq en étendant à 2012 (minimum 40). La version mèche n’a que quatre cas en TRAIN principal. Aucun ajustement de ces grammaires, donc la sortie inchangée de TWIN (54,521 %) n’est pas un score du nouveau découpage.

Le contrôle plus fréquent « arrivée d’un point de Pareto sans record » a 121 motifs TRAIN et donne 53,580 %, identique à l’histogramme. Ce contrôle n’établit aucun effet du certificat par corde. Même canon que H1-1153, ne pas sélectionner une variante du seuil sur ce même lot.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/pareto_unsupported_d1_1053.py sortie`. Réserve fermée.
