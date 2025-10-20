from graph_tool.all import *
openmp_set_num_threads(6)


graph_file = "" # e.g. "knn_15_graph.gt"
out_prefix = "" # e.g. outdir/connected_components/


G = load_graph(graph_file)

comp, hist = graph_tool.topology.label_components(G, directed=False)
for i, count in enumerate(hist):
	sub_G = GraphView(G, vfilt=comp.a == i)
	sub_G = Graph(sub_G, prune=True)
	sub_G.save(f"{out_prefix}.Component{i:08.0f}.gt.xz")