import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self._id_map = {}

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        self._id_map = {}

        magazzini = DAO.get_all_magazzini()
        rotte = DAO.get_rotte_by_anno(year)

        if magazzini is None or rotte is None:
            return

        for m in magazzini:
            self._id_map[m.id] = m

        fattori = {"autostrada": 1.0, "statale": 1.5, "sterrata": 2.0}

        for id1, id2, distanza, tipo_strada in rotte:
            u = self._id_map[id1]
            v = self._id_map[id2]
            self.G.add_edge(u, v, weight=distanza * fattori[tipo_strada])

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        if self.G.number_of_edges() == 0:
            return None, None

        pesi = [attr["weight"] for _, _, attr in self.G.edges(data = True)]
        return min(pesi), max(pesi)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0

        for _, _, attr in self.G.edges(data = True):
            if attr["weight"] < soglia:
                minori += 1

            elif attr["weight"] > soglia:
                maggiori += 1

        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    def get_shortest_path(self, soglia):
        sub_g = nx.Graph()

        for u,v, attr in self.G.edges(data = True):
            if attr["weight"] > soglia:
                sub_g.add_edge(u,v, weight = attr["weight"])

        cammino_nx = self.shortest_path_nx(sub_g)
        cammino_ric = self.shortest_path_rec(sub_g)

        return cammino_nx

    def shortest_path_nx(self, sub_g):  #1 metodo
        best_path = []
        best_cost = float("inf")

        for u, (dists, paths) in nx.all_pairs_dijkstra(sub_g, weight="weight"):
            for v, path in paths.items():

                if len(path) >= 3 and dists[v] < best_cost:
                    best_cost = dists[v]
                    best_path = path

        return best_path

    def shortest_path_rec(self, sub_g: nx.Graph):  #2 metodo
        best_path = []
        best_cost = float("inf")

        def dfs(nodo, parziale, costo_corrente):
            nonlocal best_path, best_cost
            if costo_corrente >= best_cost:
                return
            if len(parziale) >= 3:
                best_cost = costo_corrente
                best_path = list(parziale)
                return

            for vicino in sub_g.neighbors(nodo):
                if vicino not in parziale:
                    w = sub_g[nodo][vicino]["weight"]
                    parziale.append(vicino)
                    dfs(vicino, parziale, costo_corrente + w)
                    parziale.pop()

        for start in sub_g.nodes():
            dfs(start, [start], 0.0)

        return best_path


