# H+1 — La pression du jour ne se transfère pas de façon robuste à l’heure

Même origine H+1, 24 clôtures déjà disponibles à chaque calcul, lues soit en fenêtre glissante soit sur le dernier jour UTC clos. Le témoin circulaire conserve les déplacements élémentaires et le rendement total, mais change le signe de pression sur 1 463 heures en 2020 et 1 373 en 2021.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | 53,807 % |
| Correcteur par déplacement glissant | 56,231 % | 53,957 % |
| Correcteur par déplacement du jour UTC | 56,503 % | 53,851 % |
| Pression sur fenêtre glissante | 56,340 % | 54,057 % |
| Pression glissante tournée | 56,275 % | **54,275 %** |
| Pression du jour UTC | 56,395 % | 53,701 % |

Le signe de pression glissant améliore de peu son correcteur sans pression (+0,110/+0,101 point) mais ne bat pas CUT en 2020. En 2021, CUT est dépassé de +0,250 point avec un intervalle [−0,578 ; +1,213] et le témoin circularisé fait mieux. Le Brier du glissant se dégrade par rapport au correcteur de déplacement seul en 2021. Ne pas traiter la forme du jour ou son ordre comme un signal horaire validé. Ce test n’est pas une réplication J+1 du pilote gelé.

Dates de clôture, empreintes et invariance du déplacement sous rotation contrôlées. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
