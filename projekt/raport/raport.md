# Raport i walidacja potoku

## Liczby na etapach
- Sondy wejściowe: 4021
- Wiersze w blast_raw: 6420
- Unikalne sondy z trafieniem w blast_raw: 2001
- Trafienia po filtrze: 4837
- Unikalne sondy po filtrze: 1907
- Markery po wyborze najlepszego trafienia: 1547
- Nici '+': 813
- Nici '-': 734
- Warianty w VCF: 1547

## Walidacja VCF (punkt 15)
- Nagłówki ##: 4
- Unikalne liczby kolumn w wierszach danych: 103 
- Powtórzone ID: 0
- bcftools view: plik poprawny formalnie

### bcftools stats (początek)
```
# This file was produced by bcftools stats (1.25+htslib-1.25) and can be plotted using plot-vcfstats.
# The command line was:	bcftools stats  results/04_vcf/final.vcf
#
# Definition of sets:
# ID	[2]id	[3]tab-separated file names
ID	0	results/04_vcf/final.vcf
# SN, Summary numbers:
#   number of records   .. number of data rows in the VCF
#   number of no-ALTs   .. reference-only sites, ALT is either "." or identical to REF
#   number of SNPs      .. number of rows with a SNP
#   number of MNPs      .. number of rows with a MNP, such as CC>TT
#   number of indels    .. number of rows with an indel
#   number of others    .. number of rows with other type, for example a symbolic allele or
#                          a complex substitution, such as ACT>TCGA
#   number of multiallelic sites     .. number of rows with multiple alternate alleles
#   number of multiallelic SNP sites .. number of rows with multiple alternate alleles, all SNPs
# 
#   Note that rows containing multiple types will be counted multiple times, in each
#   counter. For example, a row with a SNP and an indel increments both the SNP and
#   the indel counter.
# 
# SN	[2]id	[3]key	[4]value
SN	0	number of samples:	94
SN	0	number of records:	1547
SN	0	number of no-ALTs:	0
```

### Spójność z genomem (REF, ALT)
- genom = DArT REF: 367
- genom = DArT ALT: 339
- poza (REF, ALT): 841
- spójnych (REF lub ALT): 45.6%
