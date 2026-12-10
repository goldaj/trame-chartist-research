# WORLD · Le rythme de la semaine remonte mieux jusqu’au halving de 2020

On connaît à l’avance la hauteur du halving, pas son heure. Sur **67 origines horaires** à 1–432 blocs confirmés de la hauteur 630 000, on estime le délai à partir de la distance restante. La cible est la confirmation par l’observateur de la source, avec six successeurs et une marge d’une heure ; ce n’est ni le premier instant de minage ni une horloge universelle.

| Horloge causale | Erreur absolue moyenne | Erreurs sur « dans les prochaines 24 h » |
|---|---:|---:|
| Dix minutes par bloc | 3,98 h | 2 / 67 |
| Vitesse des 144 derniers blocs confirmés | 5,30 h | 2 / 67 |
| Vitesse des 1 008 derniers blocs confirmés | 2,47 h | 1 / 67 |

Le calcul n’utilise que la hauteur et les réceptions déjà attestées à l’origine. En supprimant toutes les réceptions après une origine de contrôle, le chiffre calculé reste strictement le même.

**Un seul halving, pas 67 événements indépendants.** Ce diagnostic qualifie une horloge de token on-chain pour un futur test apparié. Il n’établit ni que cette vitesse généralisera ni qu’elle prédit le cours. Aucun ajustement, prix ou ordre, réserve fermée. Deux relectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_halving_clock.py`.
