# H1-214 FRACTURE : aligner le volume sur une rupture de prix ne bat pas CUT

**55,686 %** contre **55,714 %** (−0,028 point ; intervalle apparié [−0,078 ; +0,022] point). Coupure au milieu : 55,699 %. Volume décalé dans l'heure : 55,670 %. Brier du candidat 0,245647 contre 0,245642 ; aucun gain établi en trouvant une frontière sur les 30 variations minute.

43 800 origines, dont 43 056 ajustées à une phase TRAIN disponible ; 94 décisions changent (0,21 % pondérés), 17 des 59 mois ajustables dépassent CUT. La rupture n'est visible qu'après achèvement de la fenêtre historique et sa localisation ne désigne pas nécessairement un événement économique ou un ordre.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_214_FRACTURE.md) · [Code](../../../research/s3r_exotic/fracture_h1_214.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques ; correspondance H1/M1, causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.fracture_h1_214 --manifest input-manifest.json --out exotic214`. Réserves 2022–26 intactes.