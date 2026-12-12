with open(snakemake.input[0]) as fin, open(snakemake.output[0], "w") as fout:
    fout.write("CHROM\tPOS\tID\tREF\tALT\tSTRAND\n")
    for line in fin:
        c = line.rstrip("\n").split("\t")
        fout.write(f"{c[1]}\t{c[-1]}\t{c[0]}\t{c[14]}\t{c[15]}\t{c[12]}\n")
