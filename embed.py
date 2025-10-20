from tmvec.vectorizer import TMVec
import torch
from transformers import T5EncoderModel, T5Tokenizer
from tmvec.utils import save_embeddings
from pysam import FastxFile

input_fasta = "" # your input here
save_name = "" # your input here, e.g. outdir/test1 (creates two files outdir/test1_headers.txt, outdir/test1.npy)

#Load ProtT5
tokenizer = T5Tokenizer.from_pretrained("Rostlab/prot_t5_xl_uniref50", do_lower_case=False)
model = T5EncoderModel.from_pretrained("Rostlab/prot_t5_xl_uniref50")
device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
print(device)
model = model.to(device)
model = model.eval()

#Load the TM-Vec model
tm_vec_model_ckpt = "ref/tm_vec_cath_model_large.ckpt"
tm_vec_model_config = "ref/tm_vec_cath_model_large_params.json"
tm_vec = TMVec.from_checkpoint(checkpoint_path=tm_vec_model_ckpt, config_path=tm_vec_model_config)

# Function to truncate long sequences
TMVEC_SEQ_LIM = 1024
def trunc(v):
    if len(v) <= TMVEC_SEQ_LIM:
        return v
    else:
        idx = (len(v) - TMVEC_SEQ_LIM) // 2
        return v[idx:idx+TMVEC_SEQ_LIM]

# Read in query sequences
records = {}
with FastxFile(input_fasta) as f:
    for i, entry in enumerate(f):
        records[entry.name] = entry.sequence
# Truncate long sequences
record_lengths = [len(v) > TMVEC_SEQ_LIM for k, v in records.items()]
records = {k: trunc(v) for k, v in records.items()}

# Save headers
headers, seqs = zip(*records.items())
with open(save_name + '_headers.txt', 'w') as output:
    output.write('\n'.join(headers) + '\n')

# Embed all query sequences
queries = tm_vec.vectorize_proteins(seqs)
save_embeddings(seqs, queries, save_name) # saves as .npy
