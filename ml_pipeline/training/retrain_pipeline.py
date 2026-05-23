from ml_pipeline.preprocessing.preprocess import load_raw_data, preprocess_data, save_train_test
from ml_pipeline.training.feature_engineering import engineer_features


def run_retraining_pipeline():
    raw_df = load_raw_data()
    processed_df = preprocess_data(raw_df)

    # Save train/test datasets after preprocessing and before feature engineering.
    train_df, test_df = save_train_test(processed_df)

    train_features = engineer_features(train_df)
    test_features = engineer_features(test_df)

    return train_features, test_features


if __name__ == '__main__':
    train_features, test_features = run_retraining_pipeline()
    print('Saved train.csv and test.csv, then created feature datasets.')
