# tmvec_embedding_scripts

- `embed.py`: Calculate TM-Vec embeddings for a set of query sequences
- `search.py` Search for similar hits in a precomputed database (CATH)
- `calc_umap.py`: Construct a nearest-neighbor graph from query sequences and visualize it with UMAP
- `convert_to_graph_tool.py` + `connected_components.py`: Find connected components (or anything [graph-tool](https://graph-tool.skewed.de/static/docs/stable/quickstart.html#quickstart) can do)

## Required downloads
From [Zenodo](https://zenodo.org/records/11199459) download `cath_large.npy` and `cath_large_metadata.npy` to the `ref` folder. This is for searching against the CATH database. There are 500,328 domains in the dataset. Their metadata (CATH classification, useful for intepreting results) can be found at `ref/cath_embedding_metadata.tsv` in this repo. If you would like the sequences, you can also download `cath-domain-seqs-large.fa`.

From [Figshare](https://figshare.com/s/e414d6a52fd471d86d69?file=49181533) download `tm_vec_cath_model.ckpt` and `tm_vec_cath_model_params.json` to the `ref` folder. This is the pretrained model for embedding new sequences.

The ProtT5-XL-UniRef50 model is used as part of the embedding calculation. You do not need to do anything to download it, but for reference it is available at [huggingface](https://huggingface.co/Rostlab/prot_t5_xl_uniref50).

## Packages
Create a new conda environment from `tmvec_environment.yml`. (May require modification)

## TM-score
The TM-score ([template modeling score](https://en.wikipedia.org/wiki/Template_modeling_score)) is a value between 0 and 1 measuring the structural similarity between embeddings. TM-scores < 0.17 are typical for randomly selected unrelated proteins, and TM-scores > 0.5 imply substantial structural similarity.

The cosine similarity between two TM-Vec embeddings is intended to estimate the their TM-score. Accuracy is not guaranteed. (Note that `TM-score = cosine similarity = 1 - cosine distance`).

## Compute usage
Calculating TMVec embeddings (dimension 512) for ~4 million proteins: roughly 150 GPU-hours
Calculating KNN/UMAP for ~4 million proteins: 4 hours, 85GB on GPU
