# D1-121 · ELASTIC

**54,84 %** avec deux trajectoires alignées par déformation temporelle limitée, contre **54,52 %** pour TWIN, écart +0,32 point (IC apparié mensuel 95 % [−0,70 ; +1,43]). Quatre années devant TWIN, mais borne corrigée négative et seulement deux années devant le témoin à trajectoire tournée. Témoin diagonal 54,51 %, trajet réapparié 53,99 %. Le Brier se dégrade : 0,247828 contre 0,247736.

96 décisions changent (5,22 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Le protocole vérifie la séparation d'un vrai décalage temporel du miroir et d'une comparaison sans déformation ; test de plat, de changement d'échelle et de mutation future. Le résultat est exploratoire, aucun gain établi et aucune ouverture des réserves. TWIN et replay bit à bit ; aucune sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_121_ELASTIC.md) · [Code](../../../research/s3r_d1/elastic.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.elastic --out daily121`. Reconstituer auparavant TWIN D1-38.
