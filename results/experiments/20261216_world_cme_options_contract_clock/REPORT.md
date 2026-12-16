# WORLD · Options BTC CME : l’heure de cotation n’est pas l’heure du bulletin

Audit documentaire, sans réutiliser les liens Excel en échec. La [fiche clearing originale, pages 1–2](https://www.cmegroup.com/notices/clearing/2019/12/Chadv19-398.pdf) et l’[avis de cotation électronique](https://www.cmegroup.com/notices/electronic-trading/2019/12/20191202.html) qualifient l’instrument et la séance. Le [communiqué mensuel original du 4 février 2020](https://www.cmegroup.com/media-room/press-releases/2020/2/04/cme-group-reportsjanuary2020monthlymarketstatistics) ne donne pas une série quotidienne de l’option.

| Horloge / champ | Preuve et portée |
|---|---|
| Première séance | Trade date lundi 13 janvier 2020 ; ouverture planifiée dimanche 12 à 17 h Chicago, soit 23 h UTC. Un masque déclenché au lundi 00 h UTC retarde d'une heure l'éligibilité de cette première séance. Cela n'atteste aucune transaction à l'ouverture. |
| Pause quotidienne normale | 16–17 h Chicago, soit 22–23 h UTC l'hiver et 21–22 h UTC l'été ; utiliser la zone et le calendrier historique, pas un décalage UTC constant ni un calendrier BTC 24/7. |
| Fin de cotation de l'échéance | 16 h Londres le dernier vendredi sauf règle de jour ouvré commun UK/US (jour ouvré précédent si nécessaire), distincte de la clôture ordinaire à Chicago. Appliquer le calendrier et la zone correspondants, y compris les semaines de désynchronisation d'heure d'été. |
| Identité | Options sur futures BTC, un future sous-jacent par option, multiplicateur 5, distinctes du volume des futures. Le code BTC n'isole pas le type d’instrument ; filtrer par type avant agrégation. |
| Disponibilité statistique | Le [CME sépare rapport préliminaire et bulletin définitif](https://www.cmegroup.com/market-data/volume-open-interest.html). Aucune de leurs premières heures de disponibilité pour les deux séances de contrôle n’a été observée. La date de séance ne suffit donc pas pour admettre le volume agrégé, même quand son horloge de cotation est exacte. |

Le [communiqué de février 2020](https://investor.cmegroup.com/node/45051) n’est pas non plus un fichier journalier de cet instrument. Les agrégats mensuels toutes classes confondues ne sont pas un témoin légitime pour ce champ. La lecture établit un masque **d’éligibilité** et des filtres d’identité, non un signal, un zéro ou un délai de réception. Prochaine recherche distincte : bulletin archivé pour une séance avec ventilation par instrument et attestation d’édition, avant toute jointure. Aucun ajustement, score ni ouverture de réserve.
