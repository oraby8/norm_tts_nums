class GraphFst:
    def __init__(self):
        self._fst = None

    @property
    def fst(self):
        return self._fst
        
    @fst.setter
    def fst(self, fst_graph):
        self._fst = fst_graph
