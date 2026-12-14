# GRAM · Deux contenus du remplissage sont des alias exacts

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

1. Si deux quantifications conservent le signe de chaque lettre et ferment au même instant, elles donnent le même signe de clôture **par construction**. L’accord observé sur les fronts communs [en H+1](../20261214_h1_gap_rolling_structure/REPORT.md) et [J+1](../20261214_d1_gap_rolling_structure/REPORT.md) n’est pas une preuve indépendante de robustesse du contenu.
2. Le nouveau contenu signé proposé (signe du pas × signe de son amplitude moins la largeur du saut) est **toujours l’opposé du signe terminal**. Juste avant de fermer, le niveau se trouve dans l’intervalle gelé (sinon l’essai s’arrête) ; au pas de fermeture, il atteint un niveau strictement intérieur. La distance est donc strictement inférieure à la largeur, quelle que soit celle-ci.

Contrôle exhaustif : 6 694 fermetures sur 46 656 suites ; 4 782 avec (largeur, amplitude)=(2,1), 1 656 avec (3,1), 256 avec (3,2) ; zéro exception. Le budget de recherche doit aller vers un contenu qui change à front fixé, par exemple la magnitude **non signée** de cette distance ou le trajet vides→remplis, et qui bat ensuite un témoin de même support. Aucun BTC, fit ni réserve. Rejeu `node check.js`.