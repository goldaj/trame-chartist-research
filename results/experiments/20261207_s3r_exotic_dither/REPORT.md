# H1-191 · DITHER-H1

**55,682 %** avec la perturbation commune de clôtures minutes, contre **55,714 %** pour CUT ; écart −0,032 point (IC apparié mensuel 95 % [−0,102 ; +0,036]), une année devant CUT. Le témoin à bruit indépendant obtient 55,684 % et change **26 décisions** face au candidat (43 800 origines). Le témoin à marge fixe atteint 55,664 %.

En tout 271 décisions changent face à CUT (0,620 % de masse équilibrée), trop peu pour combler les 4,286 points jusqu'à 60 %. Les 45 clôtures M1 requises sont présentes pour 43 800 origines de score ; leur présence ne certifie pas qu'une transaction a eu lieu chaque minute. Brier 0,245639 contre 0,245642 pour CUT et 0,245636 pour le témoin indépendant. Fixture de perturbation partagée différente de son témoin, série plate, grille incomplète, avenir et échelle ; CUT et replay bit à bit. Aucun gain promu, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_191_DITHER.md) · [Code](../../../research/s3r_exotic/dither.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.dither --manifest input-manifest.json --out exotic191`. Reconstituer auparavant CUT H1-54.
