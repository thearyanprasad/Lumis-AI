from src import DataLoader


def main() -> None:
    """Main execution function for Lumis AI CSV Data Loader.
    """
    loader = DataLoader()

    try:
        # Load the newly renamed employee dataset
        df = loader.load_csv("data/employee_data.csv")

        print("\nDataset Loaded Successfully!\n")
        print(df.head())
        print("\nShape:", df.shape)

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()