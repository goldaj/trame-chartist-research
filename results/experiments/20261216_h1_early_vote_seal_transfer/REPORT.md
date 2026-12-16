# H+1 — Le vote actuel peut être scellé plus tôt, sans mieux prédire le suivant
Une heure, étudiée après sa fermeture avec un retard de disponibilité d’une heure, contient douze votes de cinq minutes. Après le huitième vote, le verdict ne peut plus changer dans **313/8 760 cas en 2020 et 372/8 760 en 2021** (3,57 % et 4,25 %). La sortie certifiée est toujours celle des douze. Le préfixe naïf n’a pas cette propriété : il diffère de la sortie complète 2 966 et 3 030 fois.

| Précision directionnelle équilibrée BTC H+1 | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | **53,807 %** |
| Vote dès 8 pas certifié, sinon état ambigu | 56,393 % | 53,594 % |
| Signe naïf des 8 premiers | 56,417 % | 53,619 % |
| Vote des 12 pas | 56,136 % | 53,721 % |
| Correcteur seulement sur vrais certificats | 56,828 % | 53,732 % |

Le Brier 2021 du correcteur avec ambiguïté baisse légèrement face à CUT (0,24795 contre 0,24822, intervalle positif sur différence de perte), pas face au vote complet. Aucun gain directionnel. La certification décrit **le token déjà en cours**, avant les quatre derniers votes ; elle ne prévoit pas l’heure cible.

Empreintes et test de mutation future vérifiés. Rejeu un fil sous verrou H1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
