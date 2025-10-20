import umap
import umap.plot
from umap.umap_ import nearest_neighbors
import numpy as np
from matplotlib import pyplot as plt
import pickle

k = 50 # Number of neighbors
outdir = "" # output directory, e.g. 'outdir/'
input_embeddings_file = "" # your input here, e.g. outdir/test1.npy

embeddings = np.load(input_embeddings_file)

# Calculate nearest neighbors graph
# nearest_neighbors returns:
# knn_indices: array of shape (n_samples, n_neighbors)
# knn_dists: array of shape (n_samples, n_neighbors)
knn = nearest_neighbors(
                        embeddings,
                        n_neighbors=k,
                        metric='cosine',
                        metric_kwds=None,
                        angular=False,
                        random_state=None,
                        )
                        

knn_pkl = open(outdir + 'knn.pkl', 'wb')
pickle.dump(knn, knn_pkl)
knn_pkl.close()

# Calculate UMAP
knn_umap = umap.UMAP(n_neighbors=k, precomputed_knn=knn).fit(embeddings)

umap_pkl = open(outdir + 'umap.pkl', 'wb')
pickle.dump(knn_umap, umap_pkl)
umap_pkl.close()

# Plot UMAP
umap.plot.points(knn_umap)

plt.savefig(outdir + 'umap.png')
