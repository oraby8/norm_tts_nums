import pytest
from pynumber_ar.graph_fst import GraphFst

def test_graph_fst_initialization():
    fst = GraphFst()
    assert hasattr(fst, "fst")
