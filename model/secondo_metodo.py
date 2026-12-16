def cammino_minimo(self, soglia):
    self._pesoMigliore = float("inf")
    self._soluzioneMigliore = None

    for nodo_inizio in self._grafo.nodes:
        parziale = [nodo_inizio]
        self.ricorsione(parziale, soglia)

    if self._soluzioneMigliore is None:
        return None, None
    return self._pesoMigliore, self._soluzioneMigliore

def ricorsione(self, parziale, soglia):

    # Calcolo il peso del cammino parziale
    peso = self.calcola_peso(parziale)

    # 1.
    if peso >= self._pesoMigliore:
        return

    # 2. AGGIORNAMENTO SOLUZIONE
    if len(parziale) >= 3:
        self._pesoMigliore = peso
        self._soluzioneMigliore = list(parziale)

    # 3. PASSI SUCCESSIVI
    ultimo = parziale[-1]
    for vicino in self._grafo.neighbors(ultimo):
        if vicino not in parziale:
            peso_arco = self._grafo[ultimo][vicino]['weight']
            if peso_arco > soglia:
                parziale.append(vicino)
                self.ricorsione(parziale, soglia)
                parziale.pop()


def calcola_peso(self, parziale):
    peso = 0
    for i in range(len(parziale) - 1):
        id1 = parziale[i]
        id2 = parziale[i + 1]

        peso += self._grafo[id1][id2]['weight']
    return peso