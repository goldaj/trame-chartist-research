# Routeur de regret observé préquentiel COUNT

[Protocole](PROTOCOL.md) gelé au commit c31b6a7fbb08b43320218a14c0199e924e78f042. 4 experts fixes +6 routeurs, 30 rejeux. Fixtures PASS : changement du label courant n'affecte pas choix courant, peut modifier suivant ; update après clôture, continuité et 16 hashes. BA en %.

| Fenêtre | N | LAST | FULL/OLD | NEW | GLOBAL30 | CELL30 | CUMGLOBAL | CUMCELL | LAG30 | SWAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020–2021 | 731 | 57.362 | 59.011 | 51.341 | 57.154 | 57.172 | 59.011 | 57.996 | 59.308 | 53.198 |
| 2020–2020 | 366 | 59.651 | 59.829 | 50.217 | 59.771 | 60.093 | 59.829 | 60.093 | 60.154 | 50.276 |
| 2021–2021 | 365 | 55.642 | 58.478 | 52.421 | 54.920 | 55.216 | 58.478 | 56.644 | 58.541 | 55.979 |

CUMGLOBAL choisit OLD 731/731 : aucune décision nouvelle, même 59,011 %. CELL30 choisit NEW 62 fois/112 changements, 57,172 %. GLOBAL30 57,154 %, CUMCELL57,996 %. Le témoin retardé monte nominalement à 59,308 %, borne vs OLD −1,603 pp ; aucun routeur ne gagne avec borne positive. CELL30 60,093 % en 2020 seulement et 55,216 % en 2021, non confirmé. L'oracle OLD/NEW reste 78,514 %, complémentarité non détectée utilement par regret local. La vraie réponse est réutilisée causalement, mais cela ne suffit pas à identifier le changement de régime. Ne pas choisir le retard ni modifier les fenêtres suivant ces résultats. [Agrégats par classe](metrics.json), [code](run.py), aucune réserve, ni promotion.
