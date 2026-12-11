import os
from src.script import load_and_clean_data, run_eda_and_plots


def main():
    input_file = os.path.join('data', 'KaggleV2-May-2016.csv')
    output_dir = 'outputs'

    # 1. Wczytanie i czyszczenie danych
    df_clean = load_and_clean_data(input_file)

    # 2. Analiza EDA i zapis wykresów
    run_eda_and_plots(df_clean, output_dir)

    # 3. Zapis oczyszczonego zbioru danych
    df_clean.to_csv(os.path.join(output_dir, 'cleaned_data.csv'), index=False)
    print("\nAnaliza zakończona! Wykresy i oczyszczone dane zapisano w folderze outputs/.")


if __name__ == '__main__':
    main()