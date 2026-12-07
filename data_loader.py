import pandas as pd

def load_and_explore(filepath):
    df = pd.read_csv(filepath, sep='\t')
    print("--- Перші 5 записів ---\n", df.head())
    print("\n--- Останні 5 записів ---\n", df.tail())
    print("\n--- Розмір DataFrame ---\n", df.shape)
    print("\n--- Типи даних ---")
    df.info()
    print("\n--- Пропущені значення ---\n", df.isnull().sum())
    print("\n--- Кількість студентів у групах ---\n", df['group'].value_counts())
    print("\n--- Унікальні значення age ---\n", df['age'].nunique())
    return df