min_pident = float(snakemake.params.pident)
min_len = float(snakemake.params.length)

with open(snakemake.input[0]) as fin, open(snakemake.output[0], "w") as fout:
    for line in fin:
        c = line.rstrip("\n").split("\t")
        if float(c[2]) >= min_pident and float(c[3]) >= min_len:
            fout.write(line)
