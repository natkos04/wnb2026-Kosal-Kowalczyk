#!/bin/bash

mamba activate edirect-env
./get_genome.sh bio_ids.txt
mamba deactivate

mkdir -p data/ref
gunzip -c GCA_001865875.1_LupAngTanjil_v1.0_genomic.fna.gz > data/ref/genome.fa

awk -F',' 'NR>=6 && (NR-6)%2==0 { print ">"$1"\n"$2 }' data/dart/DArT_SNP.csv > probes.fa
awk -F',' -v OFS='\t' 'NR>=7 && (NR-7)%2==0 { print $1, $11 }' data/dart/DArT_SNP.csv > results/dart_info_oneline.tsv

mamba activate blast-env
mkdir -p db
makeblastdb -in data/ref/genome.fa -dbtype nucl -out db/genome

blastn \
    -task blastn \
    -db db/genome \
    -query probes.fa \
    -out blast_raw.tsv \
    -evalue 1e-10 \
    -max_target_seqs 1 \
    -num_threads 4 \
    -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore"
mamba deactivate

awk -F'\t' -v OFS='\t' '$3 >= 96 && $4 >= 68' blast_raw.tsv > blast_filtered.tsv

sort -k1,1 -k12,12gr blast_filtered.tsv \
  | awk -F'\t' '!widziane[$1]++' > blast_best.tsv

awk -F'\t' -v OFS='\t' '{ print $0, ($9 < $10 ? "+" : "-") }' blast_best.tsv > dart_blast_filtered.tsv

