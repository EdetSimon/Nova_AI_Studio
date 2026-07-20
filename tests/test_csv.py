from analyzers.csv_analyzer import CSVAnalyzer

analyzer = CSVAnalyzer("../sales.csv")

analyzer.load_data()

print("\nDataset info:")
print(analyzer.dataset_info())

print("\nMissing Values:")
print(analyzer.missing_values())

print("\nData Types:")
print(analyzer.data_types())

print("\nSummary statistics:")
print(analyzer.summary_statistics())