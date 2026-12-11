with open(snakemake.input[0]) as fin, open(snakemake.output[0], "w") as fout:
    for line in fin:
        c = line.rstrip("\n").split("\t")
        strand = "+" if float(c[8]) < float(c[9]) else "-"
        fout.write(f"{line.rstrip()}\t{strand}\n")
