from pathlib import Path
import pandas as pd


class DataLoader:
    """A class to handle secure and robust loading of datasets into the Lumis AI application.
    """

    def __init__(self) -> None:
        """Initializes the DataLoader with an empty dataframe reference.
        """
        self.dataframe: pd.DataFrame | None = None

    def load_csv(self, file_path: str) -> pd.DataFrame:
        """Loads a CSV dataset safely from a local file path.

        Args:
            file_path (str): Path to the target CSV file.

        Returns:
            pd.DataFrame: The loaded dataset as a pandas DataFrame.

        Raises:
            FileNotFoundError: If the specified file does not exist.
            ValueError: If the file is not a CSV or is empty.
            RuntimeError: If the dataset cannot be parsed by pandas.
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        if path.suffix.lower() != ".csv":
            raise ValueError(
                "Only CSV files are supported."
            )

        try:
            self.dataframe = pd.read_csv(path)
            return self.dataframe

        except pd.errors.EmptyDataError:
            raise ValueError(
                "The CSV file is empty."
            )

        except Exception as e:
            raise RuntimeError(
                f"Unable to load CSV: {e}"
            )