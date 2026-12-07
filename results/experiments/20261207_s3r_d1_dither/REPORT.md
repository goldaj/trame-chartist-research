# D1-106 · DITHER

**Le bruit partagé des clôtures ne change aucune direction par rapport au témoin à bruits indépendants.** Les probabilités diffèrent, mais pas les décisions après seuil, sur 1 826 clôtures testées. DITHER atteint 54,50 % contre 54,52 % pour TWIN, écart −0,017 point (IC apparié mensuel 95 % [−0,566 ; +0,540] point).

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé, reconstruit | 54,521 % | 0,247736 |
| DITHER, trois clôtures bruitées | 54,504 % | 0,247748 |
| Rendements bruités séparément | 54,504 % | 0,247745 |
| Témoin à marge fixe | 54,224 % | 0,247770 |

Face à TWIN, 24 décisions changent (1,339 % de masse équilibrée), trop peu pour combler les 15,48 points vers l'objectif sur cette cohorte, même toutes corrigées. Le mécanisme est réellement différent dans la fixture : la petite paire positive survit dans 50 % des configurations avec prix partagé, contre 56,25 % avec deux perturbations indépendantes. Prix plat, grands mouvements, unités et futur vérifiés ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_106_DITHER.md) · [Code](../../../research/s3r_d1/dither.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.dither --out daily106`. Reconstituer auparavant TWIN D1-38.
