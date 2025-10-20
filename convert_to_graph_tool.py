import numpy as np
from graph_tool.all import *
import pickle

outdir = "" # outdir, e.g. 'outdir/'
knn_file = "" # knn*.pkl file, output from calc_umap

with open(knn_file, "rb") as f:
	knn = pickle.load(f)

g = knn[0]
n = g.shape[0]
k = g.shape[1] # or some other k

edgelist = np.zeros((n*k, 2), dtype=np.int32)

for i in range(n):
	for j in range(k):
		edgelist[i*k+j][0] = i
		edgelist[i*k+j][1] = g[i][j]

np.save(outdir + "knn_" + str(k) + "_edgelist.npy", edgelist)

# Save to graph_tools object for later connected components analysis
graph = Graph()
graph.add_edge_list(edgelist)
graph.save(outdir + "knn_" + str(k) + "_graph.gt")

# Save edge weights
# The edge weight here is the cosine distance between two embeddings
# TM-score approximation = cosine similarity = 1 - cosine distance
weights = np.reshape(knn[1], (n*k,1))
np.save(outdir + "knn_" + str(k) + "_edge_weights.npy", weights)