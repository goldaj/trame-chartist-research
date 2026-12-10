# VALID · Ne pas confondre ordre simulé et passage en or réalisé

Sur **11 571** fenêtres appariées, la frontière du premier passage devient ambiguë dans **3 745** cas avec la bande log 0,003 (32,4 %), dont **702** sont neutres quand l’on impose le même ordre haut/bas sur les deux actifs. À 0,006 : 1 840 coupes, dont 523 neutres sous l’ordre fixé ; à 0,012 : 303, dont 109. L’alias observé justifie de représenter explicitement l’ordre inconnu, mais les quatre templates synchronisent les rangs par hypothèse ; ils ne prouvent pas qu’un passage a eu lieu dans le BTC/PAXG.

Rejouer : `PYTHONPATH=. python research/trame_parallel/valid_gold_first.py`. Deux sorties identiques. Fenêtres chevauchantes, pas de fit, de direction ni de prix publié.
