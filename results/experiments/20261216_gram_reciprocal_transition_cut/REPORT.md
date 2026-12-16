# GRAM — La réciprocité des transitions fournit une frontière différente de la répétition

On ferme le token quand un arc inverse un arc déjà vu depuis la précédente coupure. La frontière diffère du témoin qui attend une répétition du même arc dans **6 180 des 6 561 mots** de longueur huit. **1 053 des 1 578** signatures qui partagent les mêmes fréquences d’états, d’arcs dirigés et extrémités ont plusieurs découpages; une signature en admet dix.

Exemple sans séjours : **0 2 1 0 1 0 1 0** donne des coupes aux pas 5 et 7, tandis que **0 1 0 2 1 0 1 0** ferme aux pas 3 et 7. Même histogramme et même premier/dernier état. Pour lire la suite on conserve le dernier état, les arcs déjà vus et le fragment ouvert. Les sorties posées sont conservées séparément. Les deux parenthésages de fusion ont donné la même réponse sur **137 781 partitions**, avec 59 049 vérifications de préfixe et 6 561 changements cycliques de noms. Le code compose des fonctions exactes, pas un format comprimé garanti.

Aucune mesure de marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats](results.json).
