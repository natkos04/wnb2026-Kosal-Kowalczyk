import re

with open(snakemake.input[0]) as fin, open(snakemake.output[0], "w") as fout:
    for line in fin:
        line = line.rstrip("\r\n")
        if not line:
            continue
        cols = line.split("\t", 1)
        snp_id = cols[0]
        info = cols[1] if len(cols) > 1 else ""
        parts = (re.split(r"[:>]", info) + ["", "", ""])[:3]
        fout.write("\t".join([snp_id] + parts) + "\n")
