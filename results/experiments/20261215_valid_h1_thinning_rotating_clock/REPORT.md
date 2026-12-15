# VALID H+1 — Faire tourner l’heure d’apprentissage ne restaure pas le gain dense

Mêmes 4 380 prévisions horaires par lot. Les deux versions rares utilisent environ **90** réponses par fenêtre de 90 jours (différence moyenne entre elles <0,003). La version dense en utilise environ 2 160.

| Baisse du score de distribution grâce au contexte | 2018–19 | 2020–21 |
|---|---:|---:|
| Mise à jour à toute heure | 0,00932 | 0,00491 |
| Une réponse par jour, même heure | 0,00502 | 0,00108 |
| Une réponse par jour, heure tournante | 0,00263 | 0,00196 |

Face à l’apprentissage dense, l’apport du contexte reste plus faible avec l’heure tournante : −0,00668 [−0,01049 ; −0,00328] et −0,00295 [−0,00446 ; −0,00158]. Face à l'heure fixe, la rotation fait moins bien 2018–19 et la différence est incertaine 2020–21. Donc l’effet du premier test ne vient pas uniquement de l’heure de collecte fixe dans ce protocole. La diminution du nombre de retours est une explication plausible, mais la répartition des observations change encore avec la rotation. La cible reste horaire, amplitude seulement, aucune conclusion de sens ou sur la réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
