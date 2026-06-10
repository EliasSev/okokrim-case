"""
Grafanalyse av bedragerianmeldelser.

Modulen inneholder funksjoner for å bygge en graf der kontoer er noder
og kanter representerer felles involvering i en anmeldelse.
"""
import networkx as nx
from .modeller import Anmeldelse


def bygg_graf(anmeldelser: list[Anmeldelse], rettet: bool = False) -> nx.Graph | nx.DiGraph:
    """
    Bygger en graf der kontoer er noder, og en kant mellom to kontoer
    betyr at de er involvert i samme anmeldelse.

    Args:
        anmeldelser: Liste med Anmeldelse-objekter.
        rettet:      Hvis True, lages en rettet graf (DiGraph) som viser
                     pengestrøm fra fornærmet til mistenkt.

    Returns:
        En rettet eller urettet graf med kontoer som noder.
    """
    G = nx.DiGraph() if rettet else nx.Graph()

    for anmeldelse in anmeldelser:
        kontoer = [
            anmeldelse.kontonr_fornaermet,
            anmeldelse.kontonr_mistenkt
        ]

        kontoer = [k for k in kontoer if k is not None]

        if len(kontoer) == 2:
            G.add_edge(kontoer[0], kontoer[1])

    return G


def finn_nettverk(G: nx.Graph | nx.DiGraph) -> list[set]:
    """
    Finner alle nettverk av kontoer som er koblet til hverandre.

    Returns:
        En liste med sett av kontoer, sortert etter størrelse.
    """
    if isinstance(G, nx.DiGraph):
        komponenter = nx.weakly_connected_components(G)
    else:
        komponenter = nx.connected_components(G)

    return [set(gruppe) for gruppe in sorted(komponenter, key=len, reverse=True)]


def finn_sentrale_kontoer(G: nx.Graph | nx.DiGraph) -> list[tuple]:
    """
    Finner kontoer som er involvert i flest anmeldelser.
    """
    sentralitet = nx.degree_centrality(G)
    return sorted(sentralitet.items(), key=lambda x: x[1], reverse=True)
