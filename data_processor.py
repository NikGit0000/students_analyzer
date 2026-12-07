def get_subject_cols(df):
    exclude = {'id', 'name', 'age', 'group', 'attendance', 'average_score', 'performance'}
    return [col for col in df.columns if col.lower() not in exclude]


def process_data(df):
    subjects = get_subject_cols(df)

#1
    df['average_score'] = df[subjects].mean(axis=1).round(2)
#2
    def get_perf(score):
        if score >= 90:
            return 'Excellent'
        elif score >= 75:
            return 'Good'
        elif score >= 60:
            return 'Satisfactory'
        else:
            return 'Poor'

    df['performance'] = df['average_score'].apply(get_perf)
#3
    print("\n--- Кількість дублікатів ---\n", df.duplicated().sum())
#4
    group_dfs = {group: group_df for group, group_df in df.groupby('group')}
    return df, group_dfs, subjects
