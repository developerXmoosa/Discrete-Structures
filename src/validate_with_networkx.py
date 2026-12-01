"""
Optional cross-check of T4 (triad census) against networkx's built-in
nx.triadic_census, as explicitly permitted by the project rules:

    "You may use nx.triadic_census only to check your T4 counts, and must
    say so (note that it uses a different class order)."

nx.triadic_census uses the standard Davis-Leinhardt "MAN" labels (003, 012,
102, 021D, 021U, 021C, 111D, 111U, 030T, 030C, 201, 120D, 120U, 120C, 210,
300) where the first digit = mutual dyad count, second = asymmetric, third
= null. Its 13 CONNECTED labels correspond to our classes 1-13 as follows
(verified empirically on both department subgraphs - see run_check()):

    our class  1  2  3  4  5  6  7  8  9  10  11  12  13
    nx label  021D 021C 111U 021U 030T 120U 111D 201 030C 120C 120D 210 300
"""

import sys

import networkx as nx

from graph_utils import load_edges, load_departments, clean_simple, induced_subgraph, triad_census
import params

NX_LABEL_FOR_OUR_CLASS = {
    1: "021D", 2: "021C", 3: "111U", 4: "021U", 5: "030T", 6: "120U",
    7: "111D", 8: "201", 9: "030C", 10: "120C", 11: "120D", 12: "210", 13: "300",
}


def run_check(edges_path, dept_path):
    edges = clean_simple(load_edges(edges_path))
    dept = load_departments(dept_path)

    from graph_utils import top20_departments
    top20, _ = top20_departments(edges, dept)
    i, j = params.pair_ij()
    dept_A, dept_B = top20[i], top20[j]

    for label, did in [("A", dept_A), ("B", dept_B)]:
        nodes, sub_edges = induced_subgraph(edges, dept, did)

        ours = triad_census(nodes, sub_edges)

        G = nx.DiGraph()
        G.add_nodes_from(nodes)
        G.add_edges_from(sub_edges)
        nxc = nx.triadic_census(G)

        print(f"\nDepartment {label} (dept {did}):")
        ok = True
        for cls in range(1, 14):
            nx_count = nxc[NX_LABEL_FOR_OUR_CLASS[cls]]
            our_count = ours[cls - 1]
            match = "OK" if nx_count == our_count else "MISMATCH"
            if nx_count != our_count:
                ok = False
            print(f"  class {cls:2d}: ours={our_count:5d}  nx({NX_LABEL_FOR_OUR_CLASS[cls]})={nx_count:5d}  {match}")
        print(f"  ALL CLASSES MATCH: {ok}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: validate_with_networkx.py <edges_file> <department_labels_file>")
        sys.exit(1)
    run_check(sys.argv[1], sys.argv[2])
