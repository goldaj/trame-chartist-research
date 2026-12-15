# GRAM · Une valeur manquante n’est pas un zéro

Sur **5 103 fenêtres distinctes masquées**, le premier seuil de rebond a une réponse unique (y compris absence certifiée) dans 2 703 cas, soit **52,97 %**. Dans 1 608 cas (31,51 %), on ne sait même pas si le seuil est franchi. Forcer l’inconnue à zéro produirait une date dans 1 092 des cas ambigus et une absence dans 1 308 autres. Les résultats pour la chute sont symétriques par construction, pas un deuxième corpus indépendant.

Quand seule une impulsion est inconnue dans cet alphabet, ses deux valeurs extrêmes donnent les bornes exactes de date. Mais dans 484 fenêtres, la valeur intermédiaire produit une **troisième date possible**. L'intervalle de dates est un certificat de bornes, pas l’ensemble exact. Une future lecture avec données manquantes pourrait émettre “franchi entre X et Y” ou “présence indéterminée”, sans traiter cet état comme un signal de marché. Cela n’autorise pas à modifier la cohorte BTC actuelle.

[Protocole](PROTOCOL.md) fixé à `4a452f2446d735ff3a86787b808158d11b6be469`, [mesures](metrics.json), [code et exemples](check.py), rejeu `python check.py`. Préfixes et symétrie vérifiés, aucune réserve ouverte.