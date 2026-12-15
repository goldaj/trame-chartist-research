# WORLD · 19 séances Cboe retrouvées à la jonction d’octobre 2019

L’ancien CSV se termine vendredi 4 octobre. Le format quotidien couvre **19/19 séances suivantes**, du lundi 7 au jeudi 31 octobre compris (18 nouvelles réponses, une déjà en cache). Ce comptage utilise le calendrier GLD comme repère indépendant, pas une hypothèse sur le contenu des fichiers. Les 3 et 4 octobre, déjà refusés, n’ont pas été sondés à nouveau ; le 1er a donné une erreur de transport et le 2 un refus HTTP.

Dans les fichiers retrouvés, **76/76** sommes calls + puts et ratios arrondis concordent, et les totaux se reconstituent à partir des catégories pour **19/19** séances. **Zéro date de chevauchement et zéro horodatage de publication dans les fichiers** : continuité calendaire sur ce seul mois, pas raccord des séries ni preuve de disponibilité intrajournalière. Les ratios, la définition du volume et le stock OI ont des questions de périmètre distinctes. Aucun backtest ni réserve.

Rejouer `python fetch.py <cache de sortie> <calendrier épinglé> <cache du 7 octobre>` puis `python check.py <cache de sortie> <ancien totalpc.csv> <calendrier épinglé>`. Les données journalières ne sont pas redistribuées.