# Blok 1
W ramach bloku 1 sformułowany został dwuosobowy zespół i przygotowane lokalne środowisko pracy (maszyna wirtualna Ubuntu 24.04 LTS uruchamiana przez Vagrant i VirtualBox z pakietami 'bash', 'gawk', 'git', 'mamba').
Opanowano podstawowe operacje w powłoce systemu Linux, w tym nawigację po systemie plików, zarządzanie katalogami i uprawnieniami, przekierowania strumieni oraz pisanie i uruchamienie prostych skryptów Bash (utworznie własnych skryptów 'start_nazwisko.sh' wypisujące użytkownika, bieżący katalog i datę).
Następnie skonfigurowano narzędzie Git z uczelnianymi adresami e-mail, wygenerowano klucze SSH ('ed25519') i połączono je z kontami na GitHub.
Założono wspólne repozytorium zespołu ('wnb2026-Kosal-Kowalczyk'), przygotowano docelową struturę katalogów projektu, skonfigurowano plik '.gitignore' (aby wykluczyć duże pliki danych, logi i pliki tymczasowe) oraz uzupełniono 'README.md' o skład zespołu i cel projektu (przejście od surowych danych DArTseq do pliku VCF).
Przetestowano również pełny przepływ w pracy zespołowej w Gicie - każda osoba dodała swój skrypt startowy na osobnej gałęzi, otworzono Pull Request, a po wzajemnej recenzji i akceptacji scalono do gałęzi 'main'.
  
# Blok 2
W ramach bloku 2 skonfigurowano dostęp do klastra obliczeniowego Wrocławskiego Centrum Sieciowo-Superkomputerowego (WCSS) za pomocą klucza SSH oraz pliku konfiguracyjnego '~/.ssh/config' (alias 'bem2'), a także przećwiczono przesyłanie plików poleceniem 'scp'.
W sesji interaktywnej na serwerze załadowano i zainicjonowano menedżer pakietów 'mamba', utworzono odizolowane środowisko 'bioinfo_base' (zawierające 'python=3.11', 'bioawk' i 'gawk'), a następie wyeksportowano jego konfigurację ('--from-history') do pliku w katalogu 'blok2/' naszego centrum repoytorium.
Opanowano pracę ze standardowymi strumieniami ('STDIN', 'STDOUT', 'STDERR'), przekierowaniami oraz potokami uniksowymi z wykorzystaniem narzędzi takich jak 'grep', 'sort', 'uniq', 'cut', 'sed' (edycja strumieniowa i konwersja formatów) oraz 'awk' i 'bioawk' (przetwarzanie danych tabelarycznych, filtrowanie, tablice asocjacyjne).
W ramach zadania kończącego blok napisano i przetestowano polecenie 'awk' ekstrahujące unikalne sondy markerów z pliku 'DArT_SNP.csv' do formatu FASTA  ('probes.fa'), weryfikując poprawność wyniku (2008 sekwencji o długości 69 nukleotydów każda).
Uzgodnioną wersję rozwiązania wraz z wyeksportowanym plikiem środowiska dołączono do gałęzi 'main' poprzez osobne gałęzie i Pull Request zatwierdzone po wzajemnej recenzji.
 
# Blok 3
W ramach bloku 3 wyszukano lokalnie (w środowisku 'biopython-env' z modułem 'Entrez') genom referencyjny łubinu wąskolistnego (*Lupinus angustifolius*, odmiana Tanjil) w bazach NCBI ('assebly', 'biosample', 'nuccore') skryptem 'find_biosample.py', zapisując numer złożenia dokumentacji projektu oraz identyfikator biopróbki w 'bio_ids.txt'.
Po przesłaniu pliku na serwer 'bem2' pobrano  genom za pomocą środowiska 'edirect-env' i skryptu 'get_genome.sh'.
Następnie rozpakowano go ('gunzip -c') do pliku 'genome.fa' w katalogu  'data/ref/' (ok. 600 MB, 13 573 sekwencje - chromosomy oraz scaffoldy).
Z pliku 'DArT_SNP.csv' wyodrębniono sondy o długości 69 nt do 'probes.fa' oraz opisy polimorfizmów SNP do 'dart_info_oneline.tsv', weryfikując zgodność i kolejność identyfikatorów.
Na serwerze w środowisku 'blast-env' zbudowano bazę nukleotydową programem 'makeblastdb' i uruchomiono mapowanie 'blastn' ('-outfmt "6 ..."'), a nastepnie przeprowadzono filtrowanie ('pident >=[ 96' oraz 'length >= 68'), rozwiązanie problemu wielu dopasowań (HSP) poprzez sortowanie po 'bitscore' i wybór najlepszego trafienia, wyznaczenie orientacji nici ('+'/'-') na podstawie 'sstart' i 'send' oraz analizę progów identyczności z ćwiczenia 3.3.
Zestawienie liczb na kolejnych etapach i wyniki porównania progów zapisano w 'blok3/statystyki.md', a skrypt odtwarzający ten etap (prowadzący do 'dart_blast_filtered.tsv') oraz wpis do dziennika włączono do 'main' poprzez gałąź, Pull Request i recenzję drugiej osoby.  

# Blok 4
W ramach bloku 4 przygotowano na serwerze katalog roboczy 'blok4/' z dowiązaniami symbolicznymi do wyników i danych z bloku 3 zawierające m.in. 'gawk', 'samtools', 'bcftools' i 'htslib' ('bgzip').
Na podstawie plików 'dart_blast_filtered.tsv' i 'dart_info_oneline.tsv' rozbito opis polimorfizu na pozycję SNP w sondzie oraz allele 'REF'/'ALT'.
Połączono tabele po identyfikatorze sondy, wyznaczono pozycję genomową SNP z uwzględnieniem orientacji nici ('+' oraz '-') i skorygowano allele względem nici plus genomu referencyjnego.
Następnie przeliczono macierz obecności alleli z 'DArT_SNP.csv' na genotypy próbek ('0/0', '0/1', '1/1', './.'), licząc kolumny od końca wiersza (z użyciem liczby próbek wyznaczonej z nagłówka), aby uniknąć błędów wynikających z przecinków dziesiętnych w cudzysłowach.
Połączone dane posortowano według chromosomu i pozycji ('LC_ALL=C sort -t$' -k1,1 -k2,2n'), zapisano do pliku 'final.vcf' i zweryfikoano poprawność struktury, brak duplikatów markerów, raport 'bcftools stats' oraz zgodność zasady w genomie ze zbiorem '{REF, ALT}' (z użyciem 'samtools faidx').
Całą ścieżkę zamknięto w skrypcie 'blok4/do_vcf.sh', wyniki kontroli i ćwiczeń 4.3-4.4 zapisano w 'blok4/walidacja.md', a skompresowany plik 'final.vcf.gz' wraz z opisem środowiska i wpisem do dziennika włączono do 'main' przez gałąź, Pull Request i recenzję drugiej osoby.

# Blok 5
W ramach bloku 5 utworzono środowisko 'snakemake-env' ('snakemake-minimal', 'graphviz' i przygotowano w repozytorium katalog 'projekt/' o docelowej strukturze ('config/config.yaml', 'workflow/Snakefile', 'workflow/envs/', 'scripts/', 'results/').
Przeniesiono dotychczasową analizę z modelu skryptowego na podejście oparte o zależności między plikami w Snakemake, z parametrami wprowadzonymi do 'config/config.yaml' oraz środowiskami przypisanymi do reguł ('--use-conda').
W 'workflow/Snakefile' zaimplementowano cztery pierwsze reguły ('extract_probes', 'extract_snp_info', 'makeblastdb' oraz 'blastn' z obsługą logów, wątków i podwojonych nawiasów klamrowych dla 'awk').
Przetestowano potok w trybie próbnym ('snakemake -n -p') i wygenerowano graf zależności reguł ('reguly.png' z 'snakemake --rulegraph' oraz 'dot').
W zakładce Issues na GitHub ustalono podział pozostałych reguł do projektu zaliczeniowego oraz zapisano wybrane rozszerzenie własne (kompresja VCF do 'final.vcf.gz' wraz z indeksem), a szkielet potoku, konfigurację, środowiska, graf reguł i wpis do dziennika włączono do 'main' przez gałąź, Pull Request i recenzję drugiej osoby.
