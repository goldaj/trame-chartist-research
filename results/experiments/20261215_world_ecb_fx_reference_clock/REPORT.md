# WORLD — Changes BCE : distinguer fixation et disponibilité

La BCE a déplacé l’heure indicative de diffusion de ses taux de référence de 14 h 30 à 16 h locales le 1er juillet 2016, sans déplacer la concertation, qui se tenait autour de 14 h 15 selon la documentation d’époque. C’est une série de référence journalière, pas du spot reçu en continu ni un taux de clôture. [Annonce](https://www.ecb.europa.eu/press/pr/date/2015/html/pr151207.en.html) · [Heure d’été explicitement prévue](https://www.ecb.europa.eu/paym/groups/pdf/fxcg/2016/0218/2016-02-18_summary.pdf) · [Méthode 2018](https://www.ecb.europa.eu/press/other-publications/convergence/html/ecb.cr201805.mt.html).

| Calendrier nominal depuis juillet 2016 | Dates TARGET théoriques | Frontière UTC après l’ancienne diffusion mais avant la nouvelle | Frontière UTC égale à la nouvelle |
|---|---:|---|---|
| Été (UTC+2) | 837 | 13 h | 14 h |
| Hiver (UTC+1) | 573 | 14 h | 15 h |
| Total | 1 410 | 1 410 frontières potentiellement anticipées | 1 410 à disponibilité non certifiée |

Le minuit UTC à la fin de chaque date est toujours après les deux horaires nominaux. Ce n’est pas un contrôle de règlement-livraison, ni une preuve de réception réelle. Le calendrier fournit des limites de simulation ; les jours d’émission et l’heure de capture de chaque observation restent à vérifier, et aucun modèle TRAME n’est réputé avoir utilisé l’ancienne règle.

Une comparaison H+1 devra garder les mêmes origines pour les deux bras, ne rendre le taux disponible à l’heure annoncée que si la réception est documentée et, sinon, comparer une garde plus prudente au témoin âge/calendrier. Ne pas traiter absence de mise à jour comme rendement nul. Pas de prix, de scores ni de réserve. [Protocole](PROTOCOL.md) · `node check.js`.
