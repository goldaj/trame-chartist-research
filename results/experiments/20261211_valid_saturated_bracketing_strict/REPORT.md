# VALID — le renversement strict apparaît à sept symboles

Aucun renversement strict à six symboles (15 625 mots). **84 sur 78 125** à sept (0,108 %) et **1 664 sur 390 625** à huit (0,426 %). Les nombres comptent l’état terminal à chaque longueur, pas les premières fermetures. Exemple `[-2,-2,2,2,1,-2,-2]` : les plis extrêmes valent −2, mais `(((-2⊕-2)⊕2)⊕(2⊕(1⊕(-2⊕-2))))` vaut +1. Cela réfute une impossibilité générale ; le mécanisme est pourtant trop rare pour justifier une course aux réglages sans vérifier d'abord son support.

Le témoin horaire simple à 55,740 % apporte 145 réparations contre 133 erreurs face à CUT. IC mensuel de la différence [−0,045 ; +0,096] point, borne corrigée −0,079. Aucun gain robuste face au candidat ou à l'histogramme. Deux relectures concordantes, aucun fit ni réserve ouverte. [Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Code](../../../research/trame_parallel/valid_saturated_bracketing_strict.py).
