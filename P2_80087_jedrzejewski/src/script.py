import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_and_clean_data(filepath):
    """Wczytuje surowe dane, usuwa anomalie i tworzy dodatkowe kolumny."""
    df = pd.read_csv(filepath)

    print("Rozmiar surowych danych:", df.shape)
    print("Brakujące wartości:\n", df.isnull().sum())

    # Konwersja dat i obliczenie czasu oczekiwania w dniach
    df['ScheduledDay'] = pd.to_datetime(df['ScheduledDay']).dt.normalize()
    df['AppointmentDay'] = pd.to_datetime(df['AppointmentDay']).dt.normalize()
    df['WaitingDays'] = (df['AppointmentDay'] - df['ScheduledDay']).dt.days

    print("\nStatystyki przed czyszczeniem:\n", df[['Age', 'WaitingDays']].describe())

    # Odfiltrowanie anomalii (wiek poza 0-110 oraz ujemny czas oczekiwania)
    df_clean = df[(df['Age'] >= 0) & (df['Age'] <= 110) & (df['WaitingDays'] >= 0)].copy()
    print("\nLiczba rekordów po czyszczeniu:", len(df_clean))

    # Zmienna docelowa jako liczba (0/1) oraz cechy pomocnicze
    df_clean['NoShow_num'] = (df_clean['No-show'] == 'Yes').astype(int)
    df_clean['SameDay'] = df_clean['WaitingDays'] == 0

    bins_wait = [-1, 0, 3, 7, 14, 30, 365]
    labels_wait = ['0 dni', '1-3 dni', '4-7 dni', '8-14 dni', '15-30 dni', '30+ dni']
    df_clean['WaitGroup'] = pd.cut(df_clean['WaitingDays'], bins=bins_wait, labels=labels_wait)

    bins_age = [-1, 17, 35, 55, 75, 110]
    labels_age = ['0-17', '18-35', '36-55', '56-75', '76+']
    df_clean['AgeGroup'] = pd.cut(df_clean['Age'], bins=bins_age, labels=labels_age)

    return df_clean


def run_eda_and_plots(df_clean, output_dir):
    """Wypisuje statystyki dla pytań badawczych i zapisuje wykresy do folderu outputs."""
    os.makedirs(output_dir, exist_ok=True)
    sns.set_theme(style="whitegrid")

    print("\nOgólny odsetek No-show (%):", round(df_clean['NoShow_num'].mean() * 100, 2))
    print("\n--- Q1: Czas oczekiwania ---")
    print(df_clean.groupby('WaitGroup', observed=False)['NoShow_num'].agg(['count', 'mean']))

    print("\n--- Q2: Wpływ SMS ---")
    print(df_clean.groupby(['SameDay', 'SMS_received'])['NoShow_num'].agg(['count', 'mean']))

    print("\n--- Q3: Wiek i choroby przewlekłe ---")
    print(df_clean.groupby('AgeGroup', observed=False)['NoShow_num'].agg(['count', 'mean']))
    print(df_clean.groupby('Hipertension')['NoShow_num'].agg(['count', 'mean']))
    print(df_clean.groupby('Diabetes')['NoShow_num'].agg(['count', 'mean']))

    # Wykres 1: Czas oczekiwania (Q1)
    wait_pct = df_clean.groupby('WaitGroup', observed=False)['NoShow_num'].mean() * 100
    plt.figure(figsize=(8, 5))
    sns.barplot(x=wait_pct.index, y=wait_pct.values, color='steelblue')
    plt.title('Odsetek nieobecności (No-show) w zależności od czasu oczekiwania')
    plt.xlabel('Czas oczekiwania na wizytę')
    plt.ylabel('Odsetek nieobecności (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'plot1_czas_oczekiwania.png'), dpi=150)
    plt.close()

    # Wykres 2: Wpływ SMS (Q2)
    sms_df = df_clean.groupby(['SameDay', 'SMS_received'])['NoShow_num'].mean().reset_index()
    sms_df['NoShow_pct'] = sms_df['NoShow_num'] * 100
    plt.figure(figsize=(8, 5))
    sns.barplot(data=sms_df, x='SameDay', y='NoShow_pct', hue='SMS_received')
    plt.title('Odsetek nieobecności a powiadomienie SMS (z podziałem na termin rezerwacji)')
    plt.xlabel('Czy wizyta umówiona na ten sam dzień?')
    plt.ylabel('Odsetek nieobecności (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'plot2_wplyw_sms.png'), dpi=150)
    plt.close()

    # Wykres 3: Grupy wiekowe (Q3)
    age_pct = df_clean.groupby('AgeGroup', observed=False)['NoShow_num'].mean() * 100
    plt.figure(figsize=(8, 5))
    sns.barplot(x=age_pct.index, y=age_pct.values, color='teal')
    plt.title('Odsetek nieobecności w zależności od grupy wiekowej pacjenta')
    plt.xlabel('Grupa wiekowa')
    plt.ylabel('Odsetek nieobecności (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'plot3_grupy_wiekowe.png'), dpi=150)
    plt.close()