PROJEKT: Analiza czynników wpływających na nieobecność pacjentów na wizytach lekarskich (Medical Appointment No-Shows)
ETAP: Etap 2 — Eksploracyjna Analiza Danych (EDA)
AUTOR: Jędrzejewski (Nr albumu / Grupa: 80087)
REPOZYTORIUM GITHUB: [TUTAJ WKLEJ LINK DO SWOJEGO REPOZYTORIUM NA GITHUBIE]

================================================================================
1. OPIS PROJEKTU
================================================================================
Celem projektu jest zbadanie struktury danych dotyczących rejestracji na wizyty medyczne (zbiór KaggleV2-May-2016.csv), oczyszczenie zbioru z anomalii (ujemny wiek oraz ujemny czas oczekiwania) oraz analiza czynników wpływających na zjawisko nieobecności pacjentów (No-show) w oparciu o trzy pytania badawcze:
- Q1: Wpływ czasu oczekiwania (WaitingDays) na prawdopodobieństwo nieobecności.
- Q2: Skuteczność powiadomień SMS z podziałem na wizyty umawiane tego samego dnia i z wyprzedzeniem.
- Q3: Wpływ wieku pacjenta oraz chorób przewlekłych (nadciśnienie, cukrzyca) na regularność wizyt.

================================================================================
2. STRUKTURA KATALOGÓW
================================================================================
P2_80087_jedrzejewski/
├── data/
│   └── KaggleV2-May-2016.csv          # Surowy zbiór danych wejściowych
├── src/
│   └── script.py                      # Moduł z funkcjami czyszczącymi dane i generującymi wykresy
├── outputs/
│   ├── cleaned_data.csv               # Oczyszczony zbiór danych po filtracji anomalii
│   ├── plot1_czas_oczekiwania.png     # Wykres odpowiedzi na pytanie Q1
│   ├── plot2_wplyw_sms.png            # Wykres odpowiedzi na pytanie Q2
│   └── plot3_grupy_wiekowe.png        # Wykres odpowiedzi na pytanie Q3
├── main.py                            # Główny plik uruchomieniowy projektu
├── requirements.txt                   # Lista wymaganych bibliotek Pythona
├── README.txt                         # Niniejsza instrukcja
└── raport.pdf                         # Raport końcowy z analizy EDA

================================================================================
3. WYMAGANIA I URUCHOMIENIE PROJEKTU (WINDOWS)
================================================================================
Wymagany Python w wersji 3.10 lub nowszej (projekt testowany na Python 3.12).

Krok 1. Instalacja wymaganych bibliotek:
    pip install -r requirements.txt
    (lub: py -3.12 -m pip install -r requirements.txt)

Krok 2. Uruchomienie analizy z głównego katalogu projektu:
    python main.py
    (lub: py -3.12 main.py)

Po wykonaniu skryptu w terminalu wyświetlą się statystyki opisowe i wyniki grupowań, a w folderze outputs/ zostaną zapisane zaktualizowane wykresy (.png) oraz oczyszczony plik danych (cleaned_data.csv).