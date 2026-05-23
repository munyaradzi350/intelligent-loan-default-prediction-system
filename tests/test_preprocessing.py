from ml_pipeline.preprocessing.data_loader import load_raw_data
from ml_pipeline.preprocessing.preprocess import DataPreprocessor

# Load training data
train_df = load_raw_data("train.csv")

# Preserve ID column
ids = train_df["ID"]

# Remove ID before training
train_df = train_df.drop(columns=["ID"])

# Initialize preprocessor
preprocessor = DataPreprocessor()

# Process dataset
processed_df = preprocessor.process(
    train_df,
    target_column="Target"
)

print(processed_df.head())

print("\nShape:")
print(processed_df.shape)

print("\nColumns:")
print(processed_df.columns.tolist())