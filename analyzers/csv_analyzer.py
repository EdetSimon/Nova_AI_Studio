import pandas as pd

class CSVAnalyzer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):

        if self.file_path.endswith(".csv"):
            self.df = pd.read_csv(self.file_path)

        elif self.file_path.endswith(".xlsx"):
            self.df = pd.read_excel(self.file_path)

        else:
            raise ValueError("Unsupported file format.")

    def dataset_info(self):

        return{
        "rows": len(self.df),
        "columns": len(self.df.columns),
        "column_names": list(self.df.columns)
    }

    def summary_statistics(self):
        return self.df.describe(include="all")

    def missing_values(self):
        return self.df.isnull().sum()

    def data_types(self):
        return self.df.dtypes

    def total_revenue(self):

        if self.df is None:
            return "No dataset is loaded."

        if "Revenue" not in self.df.columns:
            return "Revenue column not found."

        return self.df["Revenue"].sum()

    def top_product(self):

        if self.df is None:

            return "No dataset is loaded."

        if "Product" not in self.df.columns:
            return "Product column not found."

        return self.df["Product"].mode()[0]


    def top_region(self):

        if self.df is None:

            return "No dataset is loaded."

        if "Region" not in self.df.columns:
            return "Region column not found."

        return self.df["Region"].mode()[0]

    def average_revenue(self):

        if self.df is None:
            return "No dataset loaded."

        if "Revenue" not in self.df.columns:
            return "Revenue column not found."

        return self.df["Revenue"].mean()


    def generate_report(self):

        if self.df is None:
            return {"error": "No dataset loaded."}

        report = {
            "dataset": {
                "rows": len(self.df),
                "columns": len(self.df.columns)
            },

            "financial": {
                "total_revenue": self.total_revenue(),
                "average_revenue": self.average_revenue()
            },

            "performance": {
                "top_product": self.top_product(),
                "top_region": self.top_region()
            },

            "quality": {
                "missing_values": self.missing_values().to_dict()
            }
        }

        return report

















