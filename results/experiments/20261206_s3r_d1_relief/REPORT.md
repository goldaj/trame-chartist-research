# D1-102 · RELIEF

**La coupe adaptative ne bat ni TWIN ni la coupe médiane de façon robuste.** Sur 1 826 clôtures, 54,18 % contre 54,52 %, soit −0,34 point (IC apparié mensuel 95 % [−2,13 ; +1,40]). Deux années devant TWIN, 251 décisions changent. La médiane donne 54,16 % ; supprimer l'ordre intérieur donne 53,04 %. Le bras adaptatif bat ce dernier témoin (+1,14 point, quatre années, borne corrigée +0,07), pas la référence. Brier 0,247428 contre 0,247736, écart descriptif.

Les deux étages sont déterminés sans étiquette de direction, uniquement à partir de la fenêtre complète à l'origine. Fixtures de groupes déséquilibrés, prix plat, unités et futur ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_102_RELIEF.md) · [Code](../../../research/s3r_d1/relief.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.relief --out daily102`. Reconstituer auparavant TWIN D1-38.
