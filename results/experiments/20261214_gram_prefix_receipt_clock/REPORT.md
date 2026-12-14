# GRAM — la réception du dernier symbole ne suffit pas

Sur **118 098** relectures synthétiques, l'heure de disponibilité réelle du motif coïncide exactement avec le maximum des heures de réception de **tout le préfixe requis**. Attendre la réception du seul symbole final serait trop tôt dans **13 122 cas (11,11 %)** : un symbole antérieur manque encore. Rejouer chaque instant uniquement avec le préfixe déjà reçu reproduit toujours la même frontière et son signe.

Du temps de marché à la certification du préfixe, retard 0/1/2 minutes dans **22,22 % / 44,44 % / 33,33 %** des fixtures. Attendre deux minutes est conservateur dans ce modèle parce que la borne a été imposée ; sans preuve de borne sur une source réelle, ne pas s'accorder cette disponibilité. Traiter un temps de publication égal au temps de transaction comme une réception créerait une fausse précision.

Reproduction : `python gram_prefix_receipt_clock.py`. Fixtures à un symbole connu par créneau, aucune inférence de taux de latence réel, aucun prix ou score.
