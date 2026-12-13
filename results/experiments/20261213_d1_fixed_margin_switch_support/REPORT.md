# D1 · Le retournement certifié prix-volume ne ferme que 15 jours

Sur **1 826 origines** appariées, **15** jours (0,82 %) présentent un retournement dont les deux signes successifs résistent à un échange conservant exactement les marges. La médiane de fermeture est 21 h dans le jour clos. **12 exemples TRAIN** sur 1 441, sous le seuil de 40 fixé d’avance : **aucun ajustement**. Le nombre médian de paires de signes non nuls est 24 ; la rareté ne vient donc pas d’une baisse générale de la couverture horaire.

| État | TRAIN | MONITOR | Erreurs TWIN accessibles | Plafond si corrections parfaites |
|---|---:|---:|---:|---:|
| Retournement brut | 883 | 1 119 | 521 | 82,837 % |
| Retournement certifié | 12 | 15 | 6 | **54,860 %** |
| Signe certifié au dernier préfixe, sans exigence de retournement | 587 | 798 | 362 | 74,395 % |

TWIN **54,521 %**. Les six erreurs certifiées sont quatre de classe 0 et deux de classe 1. Par année d’origine (2017–21) : 4, 1, 5, 0, 5 déclenchements. Ni le retour brut, ni l’état terminal au support supérieur ne sont des preuves de pouvoir de discrimination. Ne pas assouplir la certitude ni allonger la fenêtre après ce résultat. Tester éventuellement l’état ouvert comme autre hypothèse, avec témoin mêmes marges, durée et volume, sans refaire un fit de la même fermeture.

[Préenregistrement](PROTOCOL.md) · [Code](coverage.py). Contrôles de minuit UTC avec futur modifié et trou forcé, deux sorties identiques. Aucun prix ou choix par origine publié, aucune réserve.
