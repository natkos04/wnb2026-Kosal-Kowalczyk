# Wprowadzenie do narzędzi bioinformatycznych

## Skład zespołu:
- Natalia Kosal
- Amelia Kowalczyk

## Cel projektu
Celem projektu jest stworzenie potoku, który zamienia surowe dane DArTseq i genom referencyjny w poprawny plik VCF, zawierający genotypy próbek o sprawdzonej jakości wyniku.

# Potok Snakemake dla danych DArTseq - *Lupinus angustifolius*

## 1. Opis zadania
Celem projektu jest budowa powtarzalnego i zautomatyzowanego potoku analitycznego w środowisku **Snakemake**, który na podstawie surowych danych genotypowania DArTseq ('DArT_SNP.csv') oraz genomu referencyjnego łubinu wąskolistnego przetwarza sondy, wyznacza ich położenie genomowe, koryguje allele dla dopasowań na nici przeciwnej, buduje plik **VCF** z genotypami prób oraz przeprowadza walidację i podsumowanie statystyczne wyników.

Potok przenosi logikę analiz z bloków 3 i 4 do struktury reguł Snakemake z parametryzacją w 'config/config.yaml' oraz izolowanymi środowiskami Conda/Mamba w 'workflow/envs/', tak aby można go było uruchomić w innym środowisku bez ręcznego wpisywania ścieżek, progów czy numerów kolumn.

## 2. Dane wejściowe
* **Plik DArTseq:** 'data/dart/DArT_SNP.csv'
  * Układ pliku zdefiniowany w 'config/config.yaml': nagłówek w wierszu '5', dane od wiersza '6', ID w kolumnie '1', sekwencja w kolumnie '2', informacja o SNP w kolumnie '11', początek genotypów w kolumnie '26'.
* **Genom referencyjny:** 'data/ref/genome.fa' - *Lupinus angustifolius* ('LupAngTanjil_v1.0'), numer złożenia: 'GCA_001865875.1' (ID w pliku z identyfikatorami: '4215042').
* **Pobranie / przygotowanie danych:**
  * Pobranie geonmu realizowane przez 'mamba run -n edirect-env ./get_genome.sh bio_ids.txt' (dla ID '4215042'), a następnie przygotowanie pliku referencyjnego poleceniami:
    ```bash
    mkdir -p data/ref
    gunzip -c GCA_001865875.1_LupAngTanjil_v1.0_genomic.fna.gz > data/ref/genome.fa
    ```
  * Plik 'data/dart/DArT_SNP.csv' umieszczany jest w katalogu 'data/dart' (dane wejściowe oraz baza BLAST i 'results' są wykluczone w '.gitignore').

## 3. Instrukcja uruchomienia potoku
**Uwaga dotycząca środowiska Conda:** Do poprawnego uruchomienia potoku wymagana jest **aktualna (nowa) wersja Condy** (zalecane użycie środowiska opartego o naturalną Condę/Mambę). Na starszej wersji Condy potok nie uruchamiał się poprawnie przy tworzeniu/aktywacji środowisk zdefiniowanych w 'workflow/envs' - po aktualizacji do nowszej wersji wszystkie reguły wykonują się bez błędu.

1. **Sklonowanie repozytorium i przjeście do katalogu projektu:**
   ```bash
   git clone <URL_REPOZYTORIUM>
   cd <NAZWA_REPOZYTORIUM>/projekt
   ```
2. **umieszczenie plików wejściowych** zgodnie ze ścieżkami w 'config/config.yaml':
   * 'data/dart/DArT_SNP.csv' 
   * 'data/ref/genome.fa'
3. **Aktywacja środowiska Snakemake i uruchomienie potoku:**
   ```bash
   snakemake --use-conda -c 4
   ```
   *(W zależności od konfiguracji środowiska Snakemake dopuszczalne jest także wywołanie 'snakemake-use-conda -c 4'.)*
4. **Przybliżony czas wykonania:** 'UZUPEŁNIĆ'!

## 4. Schemat potoku
Potok składa się z reguł realizujących kolejne etapy analizy:
* 'extract_probes', 'extract_snp_info' - ekstrakcja sekwencji sond i metadanych SNP
* 'makeblastdb', 'blastn' - budowa bazy BLAST i mapowanie sond do genomu referencyjnego
* 'filter_blast_hits', 'best_hit', 'add_strand', 'split_snp_info', 'join_blast_snp_info' - filtrowanie trafień, wybór najlepszego dopasowania, określenie nici i powiązanie z informacją o SNP
* 'calculate_genomic_snp', 'prepare_variant_table', 'reverse_complement_alleles' - wyznaczenie pozycji genomowych SNP, przygotowanie tabeli wariantów i dopełnienie odwrotne alleli dla nici minus
* 'convert_genotypes', 'join_genotypes', 'sort_variants', 'make_vcf' - konwersja macierzy DArT na genotypy, połączenie, sortowanie i zapis VCF
* 'compress_vcf', 'validate_and_report' - kompresja VCF ('final.vcf.gz') oraz walidacja i raportowanie

![Graf reguł Snakemake](raport/reguly.png)

## 5. liczby na kolejnych etapach
Szczegółowe zestawienie znajduje się w 'raport/statystyki.md'.

| Etap / miara | Liczba / wartość | Uwagi |
| :--- | :--- | :--- |
| Sondy wejściowe | '4021' | z 'DArT_SNP.csv' |
| Wiersze w 'blast_raw' | '6420' | wszystkie surowe dopasowania BLAST |
| Unikalne sondy z trafieniem w 'blast_raw' | '2001' | sondy posiadające przynajmniej jedno trafienie przed filtrem |
| Trafienia po filtrze | '4837' | 'evalue: 1e-10', 'min_pident: 96.0', 'min_aln_len: 68' |
| Unikalne sondy po filtrze | '1907' | sondy utrzymane po filtracji dopasowań |
| Markery po wyborze nalepszego trafienia | '1547' | po wyłonieniu najlepszego dopasowania ('best_hit') |
| Nici '+' / '-' | '813' / '734' | orientacja dopasowania dla markerów |
| Warianty w pliku VCF | '1547' | dla '94' próbek ('bcftools stats': 'number of records: 1547', 'number of samples: 94') |

## 6. Wyniki walidacji
Pełny raport walidacji znajduje się w pliku 'raport/walidacja.md'.

| Kryterium kontroli | Wynik | Status / uwagi |
| :--- | :--- | :--- |
| Odczyt przez 'bcftools view' | poprawny formalnie | brak błędów składniowych |
| Nagłówki '##' | '4' | zgodne ze strukturą pliku VCF |
| Liczba kolumn w wierszach danych | '103' | jednolita liczba kolumn we wszystkich wierszach |
| Powtórzone identyfikatory (ID) | '0' | brak duplikatów |
| Spójność z genomem ('REF', 'ALT') | '45.6%' ('367' = REF, '339' = ALT, '841' poza) | 'bcftools stats': 'number of no-ALTs: 0' |
| Dozwolone genotypy | wyłącznie '0/0', '0/1', '1/1', './.' | brak innych wartości lun nietypowych zapisów genotypów |

## 7. Rozszerzenie własne
* **Wybrane rozszerzenie:** nr 9 - **Kompresja VCF** ('final.vcf.gz' z indeksem).
* **Po co zostało zaimplementowane:** skompresowaie wynikowego pliku VCF (wraz z utworzeniem indeksu w ramach reguły 'compress_vcf' ze środowiskiem 'vcf.yaml') zmienia rozmiar pliku wynikowego oraz ułatwia szybkie przeszukiwanie i dalszą pracę narzędziami bioinformatycznymi (np. 'bcftools').
* **Co z niego wynika:** potok automatycznie wytwarza zarówno niekompresowany wynik ('results/04_vcf/final.vcf'), jak i skompresowany plik wraz z indeksem w ramach powtarzalnego wykonania Snakemake, bez ręcznych kroków po zakończeniu potoku.

## 8. Decyzje analityczne
* **Progi dopasowania BLAST ('config/config.yaml'):** ustawiono 'blast_value: 1e-10', 'min_pident: 96.0' oraz 'min_aln_len: 68'. Takie progi pozwalają odsiać przypadkowe, krótkie lub słabo dopasowane trafienia przy zachowaniu czułości na krótkie sondy DArTseq (~69 nt) oraz naturalny polimorfizm sekwencji między próbami a genomem referencyjnym łubinu wąskolistnego. Dzięki temu z '6420' surowych dopasowań ('2001' unikalnych sond) wyłaniane jest '4837' dopasowań spełniających kryteria jakości ('1907' unikalnych sond).
* **Wiele dopasowań / sondy wielokrotne ('blast_max_target_seqs: 1', wybór najlepszego trafienia):** spośród '1907' unikalnych son po filtracji część posiada więcej niż jedno dopasowanie, a ostatecznie do VCF trafia '1547' markerów po wyborze najlepszego trafienia. Wybór pojedynczego najlepszego dpasowania pozwala zachować możliwie dużo użytecznych markerów w mapowaniu bez całkowitego odrzucenia każdej sondy z wieloma trafieniami, choć wiąże się z ryzykiem błędnego przypisania pozycji w rejonach powtarzalnych lub paralogicznych (w analizach wymagających maksymalnej pewności lokacji alternatywą jest odrzucanie son wielokrotnych).
* **Scaffoldy vs chromosomy i kodowanie alleli REF/ALT:** w genomie referencyjnym *Lupinus angustifolius* ('GCA_001865875.1') sondy mapują zarówno do sekwencji chromosomowych, jak i mniejszych kontigów/scaffoldów obecnych w złożeniu - ujęcie wszystkich sekwencji z pliku FASTA pozwala zachować pełną informację o dopasowaniu w potoku. W danych DArTseq 'REF' oznacza allel referencyjny sondy DArT (niekoniecznie zasadę występującą w genomie referencyjnym), dlatego  kontroli spójności z genomem część wariantów zgadza się z 'DArT REF' ('367'), a część z 'DArT ALT' ('339'), dając łącznie '45.6%' zgodności 'REF' lub 'ALT' (przy '841' poza '{REF, ALT}' i '0' rekordach 'no-ALT'). Dla marekrów mapujących na nić przeciwną ('734' względem '813' na nici '+') sotsowane jest odwrotne dopełnienie alleli, tak aby zapis wariantów odpowiadał orientacji regonu referencyjnego.

## 9. Podział pracy z zespole
* **Natalia Kosal:** przygotowanie struktury katalogów projektu, 'config/config.yaml', środowisk Conda ('python.yaml', 'blast.yaml'), szkieletu oraz finalnej wersji 'workflow/Snakefile'.
* **Amelia Kowalczyk:** realizacja i walidacja wyników w blokach 3 i 4 (m.in. 'statystyki.md', 'walidacja.md', środowisko 'vcf.yaml'), graf reguł potoku ('raport/reguły.png'), rozszerzenie nr 9 oraz dokończenie 'workflow/Snakefile'.
