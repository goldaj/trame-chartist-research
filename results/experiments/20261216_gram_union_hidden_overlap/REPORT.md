# GRAM — Assimiler des événements masqués au silence retarde ou efface des clôtures

Les 4 096 couples synthétiques de deux flux de six pas donnent 64 signatures visibles. **512 cas** permettent de déterminer exactement la première clôture (ou sa véritable absence) avec les seules observations. À la fin du bloc, connaître les deux totaux sans connaître le détail porte ce chiffre à **1 096**, soit **584 certificats supplémentaires**, pas d'autorisation de les antidater.

En substituant des zéros aux événements inconnus, on efface **1 254** clôtures, et on en retarde **1 520** autres. Parmi les 1 024 signatures qui incluent les totaux, **55** ont un ensemble de premières clôtures non contigu (l'absence est un symbole distinct à la suite du dernier pas). Un intervalle entre bornes permettrait donc à tort des issues impossibles. La liste des mondes compatibles ne s'agrandit jamais quand arrivent les totaux.

Ce contrôle porte sur l'information disponible et la grammaire, pas sur la direction du BTC. Une prévision émise avant le bloc final n'utilise pas ses totaux. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats](results.json).
