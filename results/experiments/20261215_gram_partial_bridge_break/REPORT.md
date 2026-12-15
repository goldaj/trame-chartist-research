# GRAM : garder les segments raccordables sans inventer le pont

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [comptes](metrics.json). 1 296 chemins synthétiques avec un changement d’échelle signalé et quatre positions possibles.

- La somme sans correction classe mal **752/1 296** signes. Remplacer le rendement traversant par zéro classe encore mal **416/1 296** signes ; le contrôle sans rupture mais avec la même valeur masquée donne exactement les mêmes erreurs.
- Effacer toute la fenêtre ne certifie aucun signe. En gardant les trois variations mesurées sous un même benchmark à chaque pas et la borne connue du pas manquant, le parseur certifie **384 signes, sans erreur**, soit 29,63 % de couverture ; 912 cas restent indéterminés.

La borne est fournie par la fixture, pas apprise sur un résultat futur. En marché, sans borne externe crédible, conserver les segments internes et signaler que le signe total est inconnu. À la [frontière de valorisation GLD en mars 2015](../20261215_world_gld_fixing_2015_regime/REPORT.md), cette règle concerne le benchmark de valorisation, pas le cours négocié de GLD. Zéro de rendement, rendement inconnu et signe robuste doivent rester trois états distincts. Pas de score marché ; réserve fermée.
