# H+1 — Associer l’appel et la réponse case par case n’aide pas le prochain token

Le rythme utilise deux blocs passés de six heures, strictement clos avant l’origine. Les témoins gardent les mêmes deux blocs et les mêmes soldes, mais inversent ou tournent l’appariement. Le contrôle par rotation change le signe de couplage dans 4 616 puis 4 778 des 8 760 heures, sans changer les signes des mouvements eux-mêmes ; les trois comparateurs ont chacun 52 états observés.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | 53,807 % |
| Soldes des deux blocs seulement | 56,012 % | **54,156 %** |
| Couplage réel à positions égales | 55,983 % | 53,230 % |
| Appel lu à l’envers | 56,130 % | 53,072 % |
| Appel tourné de deux places | 55,768 % | 53,208 % |

Le couplage perd −0,029 et −0,926 point face au même correcteur par soldes, et augmente le Brier les deux années. Son écart à CUT est négatif sur les deux lots, avec intervalles mensuels appariés [−1,436 ; −0,237] et [−1,286 ; −0,019] points, exploratoires. Les témoins et la fixture séparent bien le contenu du couplage ; ce signe rythmique n’est pas utile au décodeur testé.

Empreintes et retours après clôture vérifiés, fixture qui inverse le couplage avec des soldes identiques. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
