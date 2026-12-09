# D1-711 BALANCEDHEAD · Équilibrer la perte bouge six directions

**54,605 % avec pondération, contre 54,622 % sans** pour le modèle qui apprend aussi l'ordre des extrema. Sur les 1 826 jours, seuls six changements de décision séparent les deux versions. Le rappel hausse monte de 50,763 % à 50,966 %, mais le rappel non-hausse baisse de 58,482 % à 58,244 %. Le Brier gagne 0,0000085. Différence de précision équilibrée −0,017 point, IC95 % mensuel **−0,293 à +0,254**.

| Modèle | J+1 | Brier | Rappel non-hausse / hausse |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 58,482 / 50,560 % |
| Extrema, classes équilibrées en TRAIN | 54,605 % | 0,247596 | 58,244 / 50,966 % |
| Extrema, poids uniformes | 54,622 % | 0,247605 | 58,482 / 50,763 % |
| Binaire, classes équilibrées en TRAIN | 54,419 % | 0,247668 | 59,193 / 49,644 % |
| Binaire, poids uniformes | 54,232 % | 0,247680 | 59,431 / 49,034 % |

La pondération nominale aide le binaire (+0,187 point), pas la version six classes ; l'écart de la version pondérée avec TWIN (+0,085) reste compatible avec zéro (−1,258 à +1,361). Un ajustement de la perte ne remplace ni une nouvelle information ni une validation. Expérience dérivée de D1-708 sur la même période, **pas** de confirmation indépendante de ce pilote.

TRAIN réduit les deux sens à des masses égales, et l'intercept puis le centrage utilisent la proportion effective ; ni le seuil ni les poids d'évaluation ne changent. Référence D1-708 reproduite à 10⁻¹³ près pour toutes les probabilités des deux modèles non pondérés. Deux exécutions identiques octet pour octet ; même embargo 20 jours, 1 706 corrections admissibles, réserve 2022–26 intacte.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/balancedhead_d1_711.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/balancedhead_d1_711.py daily711/a`. Archives d'audit uniquement privées, agrégats publiés.
