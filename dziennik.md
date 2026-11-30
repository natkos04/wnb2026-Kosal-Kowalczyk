#Blok 3
W ramach bloku 3 przygotowano genom referencyjny łubinu wąskolistnego oraz wyodrębniono z 'DArT_SNP.csv' sondy  długości 69 nt do pliku 'probes.fa' i informacje o polimorfizmach SNP do 'dart_info_oneline.tsv' wraz z kontrolą zgodnści identyfikatorów.
Na serwerze zbudowano bazę nukleotydową programem 'makeblastdb' i przeprowadzono napowanie sond 'blastn', a następnie opisano etapy filtrowania, wyboru najlepszego dopasowania na podstawie 'bitscore', wyznaczania orientacji nici ('+'/'-') z kolumn 'sstart' i 'send' oraz analizę progów identyczności w ćwiczeniu 3.3.
Zestawienie liczb na kolejnych etapach i wyniki porównania progów zapisano w 'blok3/statystyki.md'.











#Blok 5
W bloku 5 przygotowano powtarzalną strukturę katalogów projektu ('config/', 'data/','workflow/','workflowe/envs/','workflow/scripts/'),
konfigurację w 'config/config.yaml',
pliki środowisk, szkielet i reguły potoku w 'workflow/Snakefile'.
Przeprowadzono weryfikację działania potoku w trybie próbnym ('snakemake -n -p, obejującą 17 reguł i wygenerowano graf reguł ('snakemake --rulegraph | dot -Tpng > reguly.png')
W zakładce Issues na GitHub podział dalszych prac i reguł potoku prowadzony jest w zgłoszeniach (W tym Issue #20: "walidacja i raport z liczbami na każdym etapie".
Jako wybrane rozszerzenie z 'projekt_zaliczeniowy.pdf' ujęto walidację i raportowanie liczb na poszczególnych etapach potoku.
Zmiany z tego etapu wprowadzono poprzez gałęzie robocze. Pull Requesty, recenzję i scalanie do gałęzi 'main'.

W bloku 1 przygotowane zostało środowisko pracy, powłoka systemu linux, Git i GitHub oraz wszystkie elementy niezbędne do realizaci kolejnych bloków.

W bloku 2 przygotowano konfigurację dostępu po SSH do klastra WCSS, strukturę pracy pod środowisko 'bioinfo_base' oraz skrypt w 'awk' przekształcający plik 'DArT_SNP.csv' do formatu FASTA ('probes.fa') na potrzeby analizy bloku 3
