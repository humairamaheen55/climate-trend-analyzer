import pandas as pd

def main():
    df = pd.read_csv("data/processed/final_climate_data.csv")
    print("Dataset Loaded Successfully")
    print(df.head())

if __name__ == "__main__":
    main()