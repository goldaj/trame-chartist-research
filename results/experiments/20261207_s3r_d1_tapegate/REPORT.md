# D1-259 TAPEGATE — couverture insuffisante sur ce calendrier

[Protocole](../../../research/s3r_d1/PROTOCOL_259_TAPEGATE.md) · [Code](../../../research/s3r_d1/tapegate_d1_259.py) · [Mesures](metrics.json)

Relecture en cache des sept dates demandées. Six fenêtres qualifiées, 36 heures, au plus **six origines D1** et 17 signes horaires concordants. 1 430 757 octets versés ; un trou réseau. Empreintes contrôlées et relectures identiques.

Même avec **les 52 jeudis de 2019 sans aucune perte**, une fenêtre par date laisse au moins 38 origines de moins que le seuil d’apprentissage de 90, et aucune marge pour le contrôle. Ce n’est ni une mesure de pouvoir prédictif ni une estimation de taille confirmatoire. Mettre en pause les GET Bitfinex date par date pour D1. Reprendre uniquement si une source gratuite, dense et horodatée sans ambiguïté apporte une couverture différente ; continuer les autres familles. Aucun fit ni réserve, et le chantier H1 sur ses propres origines horaires reste distinct.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.tapegate_d1_259 --out out/d1-259`.
