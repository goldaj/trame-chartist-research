# H1-1294 · Désaccord des approximations linéaires

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/linear_approximation_disjoint_h1_1294.py). Deux replays identiques sur 43 800 origines. **Zéro fermeture** TRAIN et MONITOR pour l'hypothèse fine (même nombre de segments, aucune coupe commune), donc aucun ajustement. 55,714 % est CUT inchangé, pas un score du candidat.

Les deux témoins sont assez présents pour être ajustés : désaccord du compte et désaccord tout court donnent **exactement les mêmes probabilités** sur MONITOR pour les trois fenêtres d'entraînement ; compter une seule lecture réellement évaluée. TRAIN long, 55,629 % contre CUT 55,714 %, Brier 0,245654 contre 0,245642 ; 462 décisions changées. Ni le motif synthétique rarissime, ni ce témoin sur support plus large n'apportent un gain. Pas de modification des seuils ni accès à la réserve.

[Métriques](metrics.json).
