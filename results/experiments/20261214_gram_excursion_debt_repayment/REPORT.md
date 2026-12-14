# GRAM · La dette se rembourse depuis le dernier creux

Sur **6 561 mots synthétiques**, le creux/pic mis à jour ferme **1 904** mots, contre **1 440** si l’on gèle l’ancre à l’armement. À durée d’entrée identique, la règle dynamique ferme 464 mots supplémentaires et ferme à une autre date 150 mots que les deux règles clôturent ; dans 24 cas communs c’est même l’autre guetteur qui sort en premier. Aucune clôture simultanée : une nouvelle clôture haussière nécessite une hausse et une nouvelle clôture baissière nécessite une baisse ; ni la mise à jour dans l’autre sens, ni l’armement ne peuvent déclencher leur clôture.

Sur 171 classes ayant le même histogramme, les mêmes extrema et le même terminal, 83 contiennent des sorties différentes, dont 38 pour lesquelles même la présence d’une sortie est indéterminée. Cinq baisses puis [+1,−1,+1] ne ferment pas ; les mêmes cinq baisses puis [+1,+1,−1] ferment haussier au septième pas. Les tests de miroir, de préfixe et de monotonie passent. Le témoin de contenu résume le mot entier pour diagnostiquer une collision ; il n’est pas utilisé en temps réel. Pas de score de marché ; l’expérience suivante devrait comparer des mots à **même durée de fermeture**, pas seulement à même durée d’entrée.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
