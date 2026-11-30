#Blok 3
W ramach bloku 3 przygotowano genom referencyjny łubinu wąskolistnego oraz wyodrębniono z 'DArT_SNP.csv' sondy  długości 69 nt do pliku 'probes.fa' i informacje o polimorfizmach SNP do 'dart_info_oneline.tsv' wraz z kontrolą zgodnści identyfikatorów.
Na serwerze zbudowano bazę nukleotydową programem 'makeblastdb' i przeprowadzono napowanie sond 'blastn', a następnie opisano etapy filtrowania, wyboru najlepszego dopasowania na podstawie 'bitscore', wyznaczania orientacji nici ('+'/'-') z kolumn 'sstart' i 'send' oraz analizę progów identyczności w ćwiczeniu 3.3.
Zestawienie liczb na kolejnych etapach i wyniki porównania progów zapisano w 'blok3/statystyki.md'.
#Blok 4
W ramach bloku 4 przygotowano środowisko 'vcf-env' ('gawk', 'samtools', 'bcftools', 'htslib') w katalogu roboczym 'blok4/' z dowiązaniami symbolicznymi do wyników i danych z bloku3 ('results', 'data').
Połączono wyniki dopasowania BLAST ('dart_blast_filtered.tsv'), wyliczono współrzędne genomowe SNP z uwzględnieniem orientacji nici ('+' i '-') oraz wykonano korektę alleli na zasady komplementarne dla dopasowań na nici przeciwnej.
Następnie przekształcono dwuwierszową macierz obecności alleli a pliku 'DArT_SNP.csv' w genotypy VCF, z wykorzystaniem indeksowania kolumn od końca wiersza.
Połączono je z tabelą wariantów, posortowano wg. chromosomu i pozycji oraz wygenerowano plik 'final.vcf' zawierający '1543' rekordy dla '94' próbek.
Plik sprawdzono 'bcftools', sprawdzono jego spójność z genomem referencyjnym oraz skompresowano w celu umieszczeni repozytorium
Dodatkowo napisany został skrypt.










#Blok 1
W bloku 1 przygotowane zostało środowisko pracy, powłoka systemu linux, Git i GitHub oraz wszystkie elementy niezbędne do realizaci kolejnych bloków.

#Blok 2
W bloku 2 przygotowano konfigurację dostępu po SSH do klastra WCSS, strukturę pracy pod środowisko 'bioinfo_base' oraz skrypt w 'awk' przekształcający plik 'DArT_SNP.csv' do formatu FASTA ('probes.fa') na potrzeby analizy bloku 3
