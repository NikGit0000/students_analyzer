import pandas as pd


def filter_and_sort(df, subjects):
    print("\n--- Середній бал > 85 ---\n", df[df['average_score'] > 85])
    print("\n--- Оцінка < 60 хоча б з однієї дисципліни ---\n", df[(df[subjects] < 60).any(axis=1)])
    print("\n--- Відвідуваність < 80% ---\n", df[df['attendance'] < 80])

    sorted_df = df.sort_values(by='average_score', ascending=False)
    print("\n--- Відсортовані за середнім балом ---\n", sorted_df[['name', 'group', 'average_score']])
    print("\n--- Топ-3 студенти ---\n", sorted_df.head(3)[['name', 'group', 'average_score']])

    age_score_filter = df[(df['age'].between(18, 20)) & (df['average_score'] > 80)]
    print("\n--- Вік 18-20 та середній бал > 80 ---\n", age_score_filter)
    return sorted_df

def statistical_analysis(df, subjects):
    stats = {}
    for sub in subjects:
        stats[sub] = {
            'Середній бал': df[sub].mean().round(2),
            'Медіана': df[sub].median(),
            'Мода': df[sub].mode()[0],
            'Мін': df[sub].min(),
            'Макс': df[sub].max(),
            'Стандартне відхилення': df[sub].std().round(2),
            'Дисперсія': df[sub].var().round(2),
            'Q1 (25%)': df[sub].quantile(0.25),
            'Q3 (75%)': df[sub].quantile(0.75)
        }
    stats_df = pd.DataFrame(stats)
    print("\n--- Статистичний аналіз дисциплін ---\n", stats_df)
    return stats_df

def generate_report(df, subjects, output_path):
    subject_means = df[subjects].mean()
    best_student_row = df.loc[df['average_score'].idxmax()]

    report_data = {
        'Загальна кількість студентів': [len(df)],
        'Кількість груп': [df['group'].nunique()],
        'Загальний середній бал': [df['average_score'].mean().round(2)],
        'Найкраща дисципліна': [subject_means.idxmax()],
        'Найскладніша дисципліна': [subject_means.idxmin()],
        'Найкращий студент': [best_student_row['name']],
        'Середня відвідуваність': [df['attendance'].mean().round(2)]
    }

    report_df = pd.DataFrame(report_data)
    report_df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"\nЗвіт успішно збережено у {output_path}")
