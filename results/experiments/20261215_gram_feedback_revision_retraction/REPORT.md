# GRAM — Une correction ne doit ni ajouter un exemple ni changer une ancienne prévision

La boucle de retour garde l’identifiant d’origine, son contexte et le numéro de l’édition de la réponse. Si une correction arrive, elle **retire la contribution de l’ancienne réponse avant d’insérer la nouvelle**, au même contexte. Une rediffusion de l’ancienne version ne l’annule pas. Les prévisions déjà notées restent enregistrées.

Sur **65 536 suites synthétiques**, soit 524 288 étapes de prévision, compter les deux éditions au lieu d’en remplacer une gonfle le nombre d’exemples sur **292 864 étapes** et change **213 408 probabilités**. Faire comme si la version révisée avait été connue dès le début change **89 088 probabilités**. L’automate correctement versionné passe les 65 536 tests de préfixe et les 65 536 rejeux avec doublons et version obsolète. Chaque identifiant pèse exactement une observation quelle que soit sa chaîne d’éditions.

Dans un backtest, conserver deux lectures distinctes si nécessaire : score face à la première réponse disponible à l’époque, et score recalculé face à une vérité finale **sur les mêmes prévisions gelées**. La première mesure ne doit pas être écrasée ; la seconde ne donne aucune permission de réentraîner rétroactivement. Ceci concerne un compteur où le retrait est exact ; pour un modèle non additif, il faudrait rejouer depuis un état scellé avant la correction et garder les anciens verdicts inchangés. Aucun score de marché ; réserve fermée.

Rejeu `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
