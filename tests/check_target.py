from ml_pipeline.preprocessing.data_loader import load_raw_data

train_df = load_raw_data("train.csv")

print(train_df.columns)