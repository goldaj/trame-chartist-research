# VALID — premier routeur par prévision, sans cadence imposée

Le routeur peut changer à chaque heure ou à chaque jour. Il choisit un expert qui contredit le repère uniquement si ses derniers désaccords déjà résolus, pour le même signe de référence, ont réussi au moins 55 % du temps. Toutes les mesures ci-dessous sont sur le même lot historique 2019–21, déjà exploré ; **seul l'oracle connaît la réponse**.

| Précision équilibrée | H+1 (26 279 h) | J+1 (1 095 j) |
|---|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % |
| Majorité référence + deux experts | 54,637 % | 53,428 % |
| Routeur sans condition sur le signe | 55,368 % | 53,079 % |
| Table gelée avant MONITOR, sans mise à jour | 55,964 % | 53,268 % |
| **Routeur conditionné, libre par origine** | **55,720 %** | **54,409 %** |
| Arbitre idéal, même menu de deux experts | 87,197 % | 84,509 % |

**Conclusion.** La mémoire locale est meilleure que la majorité du même menu mais ne bat pas le repère : −0,244 point H (IC95 % par mois [−0,499 ; −0,016]) et −0,653 J ([−2,972 ; +1,738]). H : 1 633 votes changés, 791 réparations et 842 dégâts. J : 153 votes changés, 76 réparations et 77 dégâts ; le delta équilibré reste négatif malgré des comptes bruts voisins, les classes n’ayant pas le même poids. Le sélecteur change de bras entre origines consécutives **2 361 fois / 192 fois** ; ce compte inclut le retour au repère. Il ne faut donc pas confondre changement de méthode et vote différent du repère.

**Causalité du routeur.** Les résultats ne sont ingérés que si la clôture est strictement passée. Modifier une cible encore inconnue et ses suivantes ne change jamais les choix au préfixe, sur quatre coupures synthétiques. Le menu vient du recensement historique antérieur, et les experts utilisent les seuils et sorties gelées déjà [audités](../20261214_valid_oracle_dominant_branch_provenance/REPORT.md). Les fenêtres de retour d’expérience ne requièrent pas une bascule mensuelle. L’IC rééchantillonne des mois pour tenir compte de la dépendance temporelle, sans prétention confirmatoire ; on ne publie pas de Brier car le routeur émet un signe. La réserve n’est pas ouverte.

**Suite :** tester si un indicateur contemporain de confiance ou de désaccord des branches identifie où le repère risque de se tromper, plutôt que de retoucher les seuils de cette mémoire. `python per_origin_disagreement_router.py RACINE REGISTRE.json`. [Protocole](PROTOCOL.md) · [Agrégats](metrics.json).
