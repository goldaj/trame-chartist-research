# SPF 2019–20 — désaccord de taille, mais pas de signe

[Protocole](PROTOCOL.md) · [Code](check.py). Huit PDF d'origine vérifiés contre [le calendrier officiel de la Fed de Philadelphie](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/spf-release-dates.txt), de SHA identique au lot 2017–18. Après un délai expiré, une relance bornée du même fichier officiel a abouti. Toutes les publications obtenues ci-dessous ; les vrais temps intrajournaliers ne sont pas certifiés.

| Date publique | Remise→diffusion | CPI10 / PCE10 | Révision de la même fenêtre |
|---|---:|---:|---|
| 2019-03-22 | 10 j | 2,20 / 2,00 % | nouvelle fenêtre |
| 2019-05-10 | 3 j | 2,20 / 2,00 % | 0 / 0 pb |
| 2019-08-09 | 3 j | 2,20 / 2,00 % | 0 / 0 pb |
| 2019-11-15 | 4 j | 2,20 / 2,00 % | 0 / 0 pb |
| 2020-02-14 | 3 j | 2,20 / 2,00 % | nouvelle fenêtre |
| 2020-05-15 | 3 j | 2,14 / 1,87 % | −6 / −13 pb |
| 2020-08-14 | 2 j | 2,03 / 1,85 % | −11 / −2 pb |
| 2020-11-16 | 6 j | 2,12 / 1,90 % | +9 / +5 pb |

**0/6** désaccord de classe du signe sur fenêtre fixe, contre **4/6** en 2017–18. Trois révisions sont nulles sur les deux mesures ; les trois non nulles donnent des amplitudes différentes. Ne pas traiter CPI et PCE comme deux observations indépendantes ni comme une seule mesure indistincte. La date de remise avancerait la disponibilité supposée de **34 jours cumulés** sur huit éditions ; en particulier le calendrier et le PDF confirment les dates du trimestre perturbé par le shutdown (12 → 22 mars 2019). Le passage CPI/PCE 2,21/2,01 à 2,20/2,00 % entre anciennes et nouvelles fenêtres civiles n'est pas une révision comparable. Préférer le lendemain UTC et exclure l'annonce horaire sans preuve de l'heure.

Sources : URL définie dans le protocole, fichiers nommés `AAAA-Q.pdf`, texte produit par `pdftotext -layout`, calendrier local `release-dates.txt`, puis `python check.py DOSSIER` imprime empreintes et agrégats. 16 éditions qualifiées sur 2017–20, aucun fit BTC, aucune réserve. Avant tout test d'un taux nominal moins inflation anticipée, mesurer les répétitions d'une même estimation et distinguer l'horizon civil SPF de la maturité glissante du nominal.