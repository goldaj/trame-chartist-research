# D1-98 · FEARLAG-D1

**Le contexte VIX retardé n'améliore pas non plus TWIN en D1.** Sur 1 826 clôtures, 54,11 % contre 54,52 %, soit −0,42 point (IC apparié mensuel 95 % [−1,09 ; +0,17]). Deux années devant TWIN, 26 décisions changent. Le VIX retardé fait mieux que l'amplitude BTC utilisée comme témoin (52,44 %, +1,67 point, borne corrigée +0,26), mais pas mieux que TWIN seul. VIX plus ancien : 53,91 %. Brier du candidat 0,247705 contre 0,247736 pour TWIN, témoin VIX plus ancien à 0,247689.

Même cache et mêmes contrôles de disponibilité que [H1-172](../20261206_s3r_exotic_fearlag/REPORT.md), sans téléchargement additionnel. Le délai jusqu'à D+3 ne prouve pas une disponibilité historique point-en-temps. Jointure admissible sur 1 826 jours, 1 706 ajustables après la chauffe. Fixtures d'horloge, mutation future et trou ; replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_98_FEARLAG.md) · [Code](../../../research/s3r_d1/fearlag.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.fearlag --out daily98`. Reconstituer auparavant TWIN D1-38, réutiliser le cache VIX de H1-172.
