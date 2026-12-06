# D1-100 · CENTURY-D1

**Aucun des 293 profils de décisions comparables ne bat TWIN de façon robuste.** Sur 1 826 clôtures communes, le meilleur score ponctuel est **55,37 %**, obtenu par le témoin modifié de D1-47, contre **54,52 %** pour TWIN (+0,85 point, borne simultanée −3,99 points). Trois années gagnantes seulement. Le meilleur Brier ponctuel (0,246226, D1-37) n'a pas non plus de gain simultané établi.

- Sur 99 cycles recherchés, 78 archives ont fourni des sorties comparables en plus de la référence; les cycles sans sorties individuelles sont explicitement listés. 582 vecteurs deviennent 296 probabilités distinctes et 293 profils de décisions distincts après dédoublonnage.
- **197 des 293 profils** changent trop peu de décisions pour atteindre 70 % sur cette cohorte, même si tous leurs changements étaient justes. Les **96 autres** changent suffisamment de décisions en théorie, mais aucun n'atteint le seuil. Cela distingue la variété des décisions de leur justesse.
- L'enveloppe descriptive supérieure de 59,13 % ne vaut que pour la comparaison rétrospective des règles présentes. Ce n'est pas un plafond pour de nouvelles grammaires, ni une validation hors période.

Cohorte, cibles et seuils identiques vérifiés ; mois appariés, dédoublonnage, empreintes et rejeu identique. Aucun modèle réentraîné, aucune donnée individuelle publiée et aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_100_CENTURY.md) · [Code](../../../research/s3r_d1/century.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.century --out daily100`.
