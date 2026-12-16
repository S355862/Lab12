import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self._lista_nodi = []
        self._dizionario_rotte = {}
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()

        self._lista_nodi = DAO.get_all_nodi(year)
        self.G.add_nodes_from(n.id for n in self._lista_nodi)

        lista_archi = DAO.get_all_archi(year)
        for arco in lista_archi:
            id1 =  arco.id_magazzino1
            id2 = arco.id_magazzino2
            distanza = float(arco.distanza)
            if arco.tipo_strada == "autostrada":
                fattore_strada = 1
            elif arco.tipo_strada == "statale":
                fattore_strada = 1.5
            else:
                fattore_strada = 2

            weight = fattore_strada * distanza
            self.G.add_edge(id1,id2,weight=weight)
        return  self.G


    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        pesi = []
        for nodo1 in self.G: #così accedo al primo nodo
            for nodo2 in self.G[nodo1]: #in questo modo accedo al nodo 2
                if  nodo1 < nodo2:
                    pesi.append(self.G[nodo1][nodo2]['weight'])
        return  min(pesi), max(pesi)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for id1, id2, p in self.G.edges(data=True):
            peso = self.G[id1][id2]['weight']
        for peso in self.G:
            if peso < soglia:
                minori += 1

            else:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def cammino_minimo_nx(self,soglia):
        pesoMigliore = float("inf")
        percorsoMigliore = []
        g_filtrato = nx.Graph()

        for u, v, d in self.G.edges(data=True):
            if d['weight'] > soglia:
                g_filtrato.add_edge(u, v, weight=d['weight'])
        for nodo1 in g_filtrato.nodes:
            for nodo2 in g_filtrato.nodes:
                if nodo1 > nodo2:
                    costo, percorso = nx.single_source_dijkstra(g_filtrato, nodo1, nodo2, weight = 'weight')
                    if len(percorso) >= 3 and costo < pesoMigliore:
                        pesoMigliore = costo
                        percorsoMigliore = []

                        for id in percorso:
                            for n in self._lista_nodi:
                                if n.id == id:
                                    percorsoMigliore.append(n)
        return  percorsoMigliore

