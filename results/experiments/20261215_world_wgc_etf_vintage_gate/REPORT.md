# Or : une source de flux ETF datée, mais pas un historique point-in-time prêt à l’emploi

Quatre articles mensuels du World Gold Council présentent des dates et des chiffres dans le texte, distincts des graphes embarqués. On peut documenter ces **jalons** sans importer les graphes : par exemple, le graphique de l'article de mars affichait une mise à jour en décembre 2026 lors du contrôle, alors que le texte porte une date du 8 avril 2021. Ne pas traiter la courbe visible aujourd’hui comme l’édition de 2021.

| Mois de flux | Date de l'article | Flux de tonnes annoncé | Stock de tonnes annoncé |
|---|---|---:|---:|
| Janvier 2021 | [4 février](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2021/02) | +13,8 | 3 765 |
| Février 2021 | [4 mars](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows/2021/february) | −84,7 | 3 681 |
| Mars 2021 | [8 avril](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2021/04) | −107,5 | 3 574 |
| Avril 2021 | [6 mai](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2021/05) | −18,3 | 3 567 |

**Ne pas recréer le flux en différenciant les stocks d'articles successifs.** En avril les stocks affichés reculent de 7 tonnes alors que le flux annoncé est −18,3 tonnes. Le résidu de **+11,3 t** dépasse la marge maximale de 1,05 t si les deux stocks et le flux n’étaient que trois nombres arrondis au plus proche. La [note 1 d’avril](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2021/05) explique que le fournisseur revoit la liste des fonds et leurs avoirs ; cela rend plausible un changement de périmètre ou de millésime, mais ne permet pas d’attribuer ni de dater précisément ces 11,3 t. Utiliser séparément le flux explicitement annoncé et les niveaux.

Le contrôle consultait les articles et tentait leurs liens PDF/XLSX de mars ; les fichiers n’étaient pas accessibles via la consultation disponible, et la page présente une connexion pour les téléchargements. Pas de compte créé ni de données verrouillées récupérées, pas d’attestation que le texte actuel est une copie immuable. Horaire de réception absent : prochaine minuit UTC au plus tôt si seule la date de publication est établie, et noter l'incertitude d'éventuelles retouches. Une future comparaison avec les flux physiques LBMA doit séparer annonce ETF et compensation, exclure l'information du fonds cible du signal si elle le réintroduit, et compter quatre éditions, pas 120 observations indépendantes. Pas de fit ni de test réserve. `node check.mjs` refait uniquement le contrôle d’arrondi.
