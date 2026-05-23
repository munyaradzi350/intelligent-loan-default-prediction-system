import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import LabelEncoder


class DataPreprocessor:

    def __init__(self):

        self.scaler = StandardScaler()

        self.label_encoders = {}

        self.date_columns = [
            "date_approved",
            "date_disbursed",
            "first_payment_due",
            "maturity_date",
            "client_dob"
        ]

    def safe_parse_dates(self, series):

        # Try common enterprise financial date formats
        formats = [
            "%d/%m/%Y",
            "%Y-%m-%d",
            "%m/%d/%Y"
        ]

        parsed_dates = None

        for fmt in formats:

            try:

                parsed_dates = pd.to_datetime(
                    series,
                    format=fmt,
                    errors="coerce"
                )

                # If enough dates parsed successfully
                if parsed_dates.notna().sum() > 0:
                    return parsed_dates

            except Exception:
                continue

        # Final fallback parser
        return pd.to_datetime(
            series,
            errors="coerce",
            dayfirst=True
        )

    def process_dates(self, df):

        for column in self.date_columns:

            if column in df.columns:

                # Safely parse dates
                df[column] = self.safe_parse_dates(
                    df[column]
                )

                # Extract date components
                df[f"{column}_year"] = df[column].dt.year
                df[f"{column}_month"] = df[column].dt.month
                df[f"{column}_day"] = df[column].dt.day

                # Age feature
                if column == "client_dob":

                    current_year = pd.Timestamp.now().year

                    df["client_age"] = (
                        current_year -
                        df[column].dt.year
                    )

        # Loan duration feature
        if (
            "date_disbursed" in df.columns and
            "maturity_date" in df.columns
        ):

            df["loan_duration_days"] = (
                df["maturity_date"] -
                df["date_disbursed"]
            ).dt.days

        # Remove original date columns
        df = df.drop(columns=self.date_columns)

        return df

    def clean_data(self, df):

        # Remove duplicates
        df = df.drop_duplicates()

        # Numerical columns
        numeric_columns = df.select_dtypes(
            include=['int64', 'float64']
        ).columns

        # Numerical imputation
        num_imputer = SimpleImputer(
            strategy='median'
        )

        df[numeric_columns] = num_imputer.fit_transform(
            df[numeric_columns]
        )

        # Categorical columns
        categorical_columns = df.select_dtypes(
            include=['object']
        ).columns

        # Categorical imputation
        cat_imputer = SimpleImputer(
            strategy='most_frequent'
        )

        df[categorical_columns] = cat_imputer.fit_transform(
            df[categorical_columns]
        )

        return df

    def encode_categorical(self, df):

        categorical_columns = df.select_dtypes(
            include=['object']
        ).columns

        for column in categorical_columns:

            le = LabelEncoder()

            df[column] = le.fit_transform(
                df[column].astype(str)
            )

            self.label_encoders[column] = le

        return df

    def scale_features(self, df, target_column):

        X = df.drop(columns=[target_column])

        y = df[target_column]

        X_scaled = self.scaler.fit_transform(X)

        X_scaled = pd.DataFrame(
            X_scaled,
            columns=X.columns
        )

        X_scaled[target_column] = y.values

        return X_scaled

    def process(self, df, target_column):

        # Process dates
        df = self.process_dates(df)

        # Clean data
        df = self.clean_data(df)

        # Encode categoricals
        df = self.encode_categorical(df)

        # Scale features
        df = self.scale_features(
            df,
            target_column
        )

        return df
