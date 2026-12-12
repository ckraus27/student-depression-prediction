
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def test_dataset_loads():
    df = pd.read_csv("data/Student_Depression_Dataset.csv")
    assert df.shape == (4464, 13)

def test_dataset_has_no_missing_values():
    df = pd.read_csv("data/Student_Depression_Dataset.csv")
    assert df.isnull().sum().sum() == 0

def test_decision_tree_trains():
    df = pd.read_csv("data/Student_Depression_Dataset.csv")

    X = pd.get_dummies(
        df[["Health_condition"]],
        drop_first=False
    )
    y = df["Depression"]

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)

    predictions = model.predict(X)

    assert len(predictions) == len(y)
    assert set(predictions).issubset({"Yes", "No"})
