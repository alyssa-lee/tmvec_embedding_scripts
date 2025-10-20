from tmvec.database import build_vector_index, query, get_metadata_for_neighbors
from tmvec.utils import save_results
import numpy as np

input_headers_file = "" # your input here, e.g. outdir/test1_headers.txt
input_embeddings_file = "" # your input here, e.g. outdir/test1.npy

k_nearest = 10 # how many nearest matches to find for each input embedding

save_file = "" # tsv for output, e.g. outdir/test1_cath_hits.tsv

embeddings = np.load("ref/cath_large.npy")
headers = np.load("ref/cath_large_metadata.npy")

with open(input_headers_file, 'r') as input:
    input_headers = input.read().split('\n')

index = build_vector_index(embeddings)

queries = np.load(input_embeddings_file)

# Return the nearest neighbors
values, indexes = query(index, queries, k_nearest)
# Return the metadata for the nearest neighbor results
near_ids = get_metadata_for_neighbors(indexes, headers)

# save tabular
save_results(values, near_ids, input_headers, save_file)