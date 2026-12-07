from data_loader import load_and_explore
from data_processor import process_data
from data_analyzer import filter_and_sort, statistical_analysis, generate_report


def main():
    filepath = 'data/students.csv'
    output_path = 'output/students_report.csv'

    df = load_and_explore(filepath)
    df, group_dfs, subjects = process_data(df)
    filter_and_sort(df, subjects)
    statistical_analysis(df, subjects)
    generate_report(df, subjects, output_path)


if __name__ == '__main__':
    main()
