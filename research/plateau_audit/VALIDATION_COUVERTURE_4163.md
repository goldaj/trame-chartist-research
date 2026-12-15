# Vérification reproductible de la couverture de lecture
 
- Corpus obligatoire : archive du commit `9a36794b858a3a8cb605e88c2f3aa98447f4b132` ; classement lexicographique des `results/experiments/*/REPORT.md` directs, rangs à partir de 1.
- Contrôle : [verify_reading_coverage.py](verify_reading_coverage.py), qui exige le bon rang **et** le chemin de son rapport dans la fiche (lien sur ligne du rang ou sous son en-tête). Un titre de lot, un compteur terminal et un lien de synthèse hors fiche ne satisfont pas le contrôle.
- Vérification initiale sur l’archive des lots au commit `da26048eaca0158274bbd53cbce485cf8f074eb1` : 4 063 appariés, 100 manquants. Plages 3561–3620, 3881–3890, 3951–3970 et 3981–3990.
- Reprise : chaque texte manquant relu intégralement, une fiche propre avec lien et limite dans [R01](reading/RECONCILIATION_R01.md) à [R10](reading/RECONCILIATION_R10.md). Rejoué sur l’archive initiale et ces dix fichiers, récupérés à partir du dépôt : **4 163 rangs appariés sur 4 163, zéro manquant**. Le contrôle automatique vérifie la traçabilité, pas l’exactitude scientifique de chaque fiche.
- Les documents atypiques admissibles traités dans [A01](ANNEXE_RAPPORTS_ATYPIQUES_A01.md), [A02](ANNEXE_RAPPORTS_ATYPIQUES_A02.md) et [A03](ANNEXE_RAPPORTS_ATYPIQUES_A03.md) ne sont pas inclus dans le dénominateur. Les anciens rapports réels potentiellement liés à la réserve sont écartés, sans utiliser leurs métriques.

Rejeu : `python research/plateau_audit/verify_reading_coverage.py CORPUS_EXTRAIT ARCHIVE_TAR_GZ [FICHES_ADDITIONNELLES...]`. Recharger un tarball récent incluant les dix fiches rend le dernier argument inutile. [Synthèse](SYNTHESE_CORPUS_4163.md).
