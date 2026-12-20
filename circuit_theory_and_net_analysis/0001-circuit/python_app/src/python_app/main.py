import argparse
from typing import Any
import os
import json
import xml.etree.ElementTree as et
import textwrap
import networkx as nx
from networkx.readwrite import json_graph

_EDGES = "Edges"


def parse_cli_args():
    parser = argparse.ArgumentParser(description="Graph analyzer")

    # Positional argument (required)
    parser.add_argument(
        "filepath",
        type=str,
        help="The input file (in kicadxml format) location",
    )
    parser.add_argument(
        "--cc-dfs", action="store_true", help="Connected components via DFS"
    )
    parser.add_argument(
        "--cc-bfs", action="store_true", help="Connected components via BFS"
    )
    parser.add_argument("--start-vertex", type=str, help="The start vertex for graph traversal", default="BT1")
    parser.add_argument("--start-vertices", type=str, help="The start vertices for graph traversal", default="BT1")
    parser.add_argument(
        "--cc-union-find",
        action="store_true",
        help="Connected components via Union-Find",
    )

    return parser.parse_args()


def parse_kicadxml_file(file_path: str):
    tree = et.parse(file_path)
    root = tree.getroot()

    graph = nx.MultiGraph()

    for comp in root.findall("./components/comp"):
        ref = comp.attrib["ref"]
        val = comp.findtext("value", default="")
        graph.add_node(ref, value=val)

    for net in root.findall("./nets/net"):
        net_name = net.attrib["name"]
        refs = [node.attrib["ref"] for node in net.findall("node")]
        for i in range(len(refs)):
            for j in range(i + 1, len(refs)):
                graph.add_edge(refs[i], refs[j], key=net_name, net=net_name)

    return graph


def get_tmp_directory_or_fail():
    tmp_dir = os.environ.get("APP_TMP_DIR")
    if tmp_dir is None:
        raise ValueError("APP_TMP_DIR environment variable is not set")
    return tmp_dir


def do_find_connected_components_dfs(
    graph: nx.MultiGraph[Any, dict[str, Any], dict[str, Any]],
    start_vertex: str = "BT1",
    depth_limit=3,
) -> None:
    tree = nx.dfs_tree(graph, source=start_vertex, depth_limit=depth_limit)
    edges = list(nx.dfs_edges(graph, source=start_vertex))
    labeled_edges = list(
        nx.dfs_labeled_edges(graph, source=start_vertex, depth_limit=depth_limit)
    )
    predecessors = nx.dfs_predecessors(
        graph, source=start_vertex, depth_limit=depth_limit
    )
    successors = nx.dfs_successors(graph, source=start_vertex, depth_limit=depth_limit)
    preorder = list(nx.dfs_preorder_nodes(graph, source=start_vertex))
    postorder = list(nx.dfs_postorder_nodes(graph, source=start_vertex))

    print(
        textwrap.dedent(f"""
    ==========================
    Depth First Search (DFS)
    ==========================
    Tree: {tree}
    {_EDGES}: {edges}
    Labeled edges: {labeled_edges}
    Predecessors: {predecessors}
    Successors: {successors}
    Pre-order: {preorder}
    Post-order: {postorder}
    --------------------------
    """)
    )
    with open(f"{get_tmp_directory_or_fail()}/connected_components_dfs.json", "w") as file:
        json.dump({
            "tree": json_graph.node_link_data(tree),
            "edges": edges,
            "labeled_edges": labeled_edges,
            "predecessors": predecessors,
            "successors": successors,
            "preorder": preorder,
            "postorder": postorder,
        }, file, indent=2)


def do_find_connected_components_bfs(
    graph: nx.MultiGraph[Any, dict[str, Any], dict[str, Any]],
    start_vertex: str = "BT1",
    start_vertices: tuple[str, ...] = ("BT1",),
    depth_limit=3,
) -> None:
    tree = nx.bfs_tree(graph, source=start_vertex, depth_limit=depth_limit)
    edges = list(nx.bfs_edges(graph, source=start_vertex, depth_limit=depth_limit))
    labeled_edges = list(nx.bfs_labeled_edges(graph, sources=start_vertices))
    generic_bfs_edges = list(
        nx.generic_bfs_edges(graph, source=start_vertex, depth_limit=depth_limit)
    )
    layers = list(nx.bfs_layers(graph, sources=start_vertices))
    predecessors = [(target, source) for (source, target) in edges]
    successors = list(
        nx.bfs_successors(graph, source=start_vertex, depth_limit=depth_limit)
    )
    descendants_at_distance = nx.descendants_at_distance(
        graph, source=start_vertex, distance=1
    )

    print(
        textwrap.dedent(f"""
    ==========================
    Breadth First Search (BFS)
    ==========================
    Tree: {tree}
    {_EDGES}: {edges}
    Labeled edges: {labeled_edges}
    Generic BFS edges: {generic_bfs_edges}
    Layers: {layers}
    Predecessors: {predecessors}
    Successors: {successors}
    Descendants at distance: {descendants_at_distance}
    --------------------------
    """)
    )
    with open(f"{get_tmp_directory_or_fail()}/connected_components_bfs.json", "w") as file:
        json.dump({
            "tree": json_graph.node_link_data(tree),
            "edges": edges,
            "labeled_edges": labeled_edges,
            "generic_bfs_edges": generic_bfs_edges,
            "layers": layers,
            "predecessors": predecessors,
            "successors": successors,
            "descendants_at_distance": sorted(descendants_at_distance),
        }, file, indent=2)


def main():
    args = parse_cli_args()
    graph = parse_kicadxml_file(args.filepath)

    print("Nodes:", list(graph.nodes(data=True)))
    print(f"{_EDGES}:", list(graph.edges(data=True, keys=True)))

    if args.cc_dfs:
        do_find_connected_components_dfs(graph, start_vertex=args.start_vertex)
    if args.cc_bfs:
        do_find_connected_components_bfs(graph, start_vertex=args.start_vertex, start_vertices=args.start_vertices.split(","))


if __name__ == "__main__":
    main()
