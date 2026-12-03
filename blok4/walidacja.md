# Walidacja pliku VCF

## Kontrole podstawowe (15.1)

* **Liczba wierszy nagłówkowych ('##'):** '4'
* **Liczba rekordów wariantów:** '1543'
* **Liczba kolumn we wszystkich wierszach danych:** '103'
* **Liczba zduplikowanych identyfikatorów markerów ('ID'):** '0'

## Kontrola formalna i statystyki 'bcftools' (15.2)

* **'bcftools view final.vcf > /dev/null':** plik poprawny formalnie
* **Liczba próbek:** '94'
* **Liczba rekordów:** '1543' ('1460' SNP, '83' bez allelu alternatywnego 'no-ALTs')
* **Tranzycje ('ts'):** '797'
* **Transwersje ('tv'):** '663'
* **Tranzycja do transwersji ('Ts/Tv):** '1.20'

## Spójność alleli z genomem referencyjnym (15.3)

* **'genom = DArT REF':** '350'
* **'genom = DArT ALT':** '316'
* **'poza {REF, ALT}' :** '877'
* **Odsetek spójnych:** '43,2%'

## Interpretacja

W DArT kolumna 'REF' to allel referencyjny sondy, nie genomu referencyjnego, dlatego zarówno 'genom - DArT REF', jak i 'genom = DArT ALT' występują w dużej liczbie.
Niezgodności poza '{REF, ALT}' wynikają z różnic genetycznych między badanymi liniami łubny wąskolistnego a złożeniem referencyjnym i dopasowań krótkich sond DArT.

## Wniosek ćwiczenie 4.3

Pułapka przesunięcia kolumn ('start = 26')
Po ustawieniu stałej wartości zamiast dynamicznego wyliczania pierwszej kolumny genotypów od końca wiersza ('start = NF - nsamp +1') program nie zgłasza żadnego błędu czy ostrzeżenia, bo 'awk' traktuje wskazane pola jako poprawne indeksy kolumn.
W wierszach danych zawierających liczby z przecinkiem dziesiętnym w cudzysłowie dochodzi jednak do przesunięcia pól i odczytu fragmentów liczb zamiast wywołań alleli, co zfałszowuje rozkład genotypów (część wywołań wpdada w gałąź 'else' jako './.', a część przyjmuje fałszywe wartości).

## Wniosek ćwiczenie 4.4

Spójność z genomem przed i po korekcie nici ('step1_cote.tsv' vs 'step2_core_rc.tsv')
Po korekcie nici ('step2_core_rx.tsv'): 'genom = DArT REF' : '350', 'genom = DArT ALT':'316', 'poza{REF, ALT}': '877'('43.2%' spójnych).
Dla sond zmapowanych do nici przeciwnej ('strand == "-") raport DArT podaje allele w orientacji sondy.
Genom referencyjny jest zapisany w orientaci nici '+'.
Zmiana alleli na zasady komplementarne sprowadza je do orientacji nici '+' genomu referencyjnego, dzięki czemu udział pozycji poza zbiorem '{REF, ALT}' spada względem tabeli 'step1_core.tsv' sprzed korekty nici.
