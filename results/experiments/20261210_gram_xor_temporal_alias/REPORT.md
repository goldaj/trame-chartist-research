# GRAM — écrire le triangle comme deux changements de paire

Trois relations simultanées entre signes ont toujours une parité paire. Si deux arêtes sont prises au même instant, la troisième est entièrement déterminée à cet instant ; le triangle asynchrone ne mesure alors que le changement de cette paire. Plus généralement, pour AB à l’instant a, BC à b et AC à c, la parité est exactement celle du **changement BC de a à b et AC de a à c**, combinés par XOR. Le triangle reste une frontière causale différente du conflit local réémis, mais un meilleur témoin encode également les deux changements appariés, sans structure de graphe.

Vérifié sur **512 clichés triples**, deux replays, aucun marché. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/cef18374fcc11110adc33a9ff7e9448212f1de6a).
