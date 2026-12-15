# GRAM — Une réponse tardive doit apprendre dans le contexte de sa prévision

La grammaire garde un identifiant et son contexte à l’instant de la prévision. Quand la réponse devient disponible, c’est **ce contexte scellé** qui reçoit la mise à jour, pas le contexte courant. La sortie ne change pas rétroactivement.

Sur **20 736 suites synthétiques** à quatre origines (82 944 prévisions), le témoin qui apprend dans le contexte courant utilise des réponses réellement disponibles, mais les attribue **20 736 fois** à la mauvaise cellule et change **25 104 probabilités**. Le témoin qui suppose un délai systématique d’un pas consomme **41 472 réponses avant leur réception** et change **24 480 probabilités**. Les compteurs de réponses et de prévisions ne sont pas interchangeables : une mauvaise admission peut contaminer plusieurs prévisions, ou n’en changer aucune.

Les **82 944 mutations** d’une réponse encore en attente préservent les prévisions antérieures à sa réception. Les **20 736 rejeux** avec lot simultané réordonné et dupliqué sont identiques pour le compte par cellule : aucune information n’est inventée et un identifiant n’est accepté qu’une fois. Ce résultat porte sur un compteur commutatif ; un futur modèle dont les mises à jour ne commutent pas devra définir une fusion de lot déterministe, sans inférer un ordre non observé.

La cadence des prévisions reste fixe dans la fixture. La frontière testée concerne la fermeture d’un **token de retour**, pas la durée de la bougie. Cela laisse le choix d’apprendre à chaque nouvelle réponse effectivement disponible, sur H+1 et J+1, sans mettre à jour l’expert d’un autre contexte. Aucun score de marché ; réserve fermée. Rejeu `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
