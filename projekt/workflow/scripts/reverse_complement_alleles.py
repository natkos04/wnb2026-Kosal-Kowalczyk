rc = str.maketrans("ATCGatcg", "TAGCtagc")

with open(snakemake.input[0]) as fin, open(snakemake.output[0], "w") as fout:
    fout.write(fin.readline())
    for line in fin:
        c = line.rstrip("\n").split("\t")
        if c[5] == "-":
            c[3] = c[3].translate(rc)[::-1]
            c[4] = c[4].translate(rc)[::-1]
        fout.write("\t".join(c) + "\n")
