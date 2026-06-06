# IMPORT LIBRARIES

import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# LOAD DATASET
print("\nLoading IPL dataset...")

df = pd.read_csv("Kaggle-IPL-dataset.csv")

print("\nDataset Loaded Successfully!")

print("\nFirst 5 Rows:")
print(df.head())


# SELECT IMPORTANT COLUMNS

print("\nSelecting useful columns...")

required_columns = [
    "team1",
    "team2",
    "venue",
    "toss_winner",
    "toss_decision",
    "winner"
]

df = df[required_columns]

print("\nSelected Columns:")
print(df.head())


# CLEAN DATA
print("\nCleaning dataset...")

# Remove rows with missing values
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

print("\nDataset After Cleaning:")
print(df.head())

print(f"\nTotal Rows After Cleaning: {len(df)}")


# ENCODE CATEGORICAL FEATURES

print("\nEncoding categorical columns...")

encoder = LabelEncoder()

categorical_columns = [
    "team1",
    "team2",
    "venue",
    "toss_winner",
    "toss_decision",
    "winner"
]

# Encode all categorical columns
for column in categorical_columns:

    df[column] = encoder.fit_transform(df[column])

print("\nEncoded Dataset:")
print(df.head())

# FEATURES AND TARGET

print("\nCreating features and target...")

X = df[[
    "team1",
    "team2",
    "venue",
    "toss_winner",
    "toss_decision"
]]

y = df["winner"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

# SPLIT DATASET

print("\nSplitting dataset into training and testing sets...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

print(f"\nTraining Rows: {len(X_train)}")
print(f"Testing Rows: {len(X_test)}")


# DEFINE MODELS

models = {

    "Logistic Regression": LogisticRegression(
        max_iter=1000
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ),

    "XGBoost": XGBClassifier(
        eval_metric="mlogloss",
        random_state=42
    )
}


# TRAIN AND EVALUATE MODELS

results = []

print("\n================================================")
print("TRAINING AND EVALUATING MODELS")
print("================================================")

for model_name, model in models.items():

    print(f"\nTraining {model_name}...")


    # TRAIN MODEL
    model.fit(X_train, y_train)

 
    # MAKE PREDICTIONS
    predictions = model.predict(X_test)

    # EVALUATION METRICS
   
    accuracy = accuracy_score(
        y_test,
        predictions
    )

    f1 = f1_score(
        y_test,
        predictions,
        average="weighted"
    )

    cm = confusion_matrix(
        y_test,
        predictions
    )

  
    # SAVE RESULTS


    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "F1 Score": f1
    })

 
    # PRINT RESULTS
   

    print("\n------------------------------------------")
    print(f"{model_name} RESULTS")
    print("------------------------------------------")

    print(f"\nAccuracy Score: {accuracy:.4f}")

    print(f"F1 Score: {f1:.4f}")

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

# FINAL COMPARISON TABLE


results_df = pd.DataFrame(results)

print("\n================================================")
print("FINAL MODEL COMPARISON")
print("================================================")

print(results_df)

# FIND BEST MODEL


best_model = results_df.sort_values(
    by="Accuracy",
    ascending=False
).iloc[0]

print("\n================================================")
print("BEST MODEL")
print("================================================")

print(f"Model Name : {best_model['Model']}")

print(f"Accuracy   : {best_model['Accuracy']:.4f}")

print(f"F1 Score   : {best_model['F1 Score']:.4f}")

print("\nMachine Learning project completed successfully.")

