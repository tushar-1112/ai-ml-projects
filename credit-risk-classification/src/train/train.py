import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from joblib import dump
import sys, os

def train(data_csv, model_out='models/model.joblib'):
    df = pd.read_csv(data_csv)
    # For skeleton: assume last column is target
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=10, random_state=42)
    clf.fit(X_train, y_train)
    os.makedirs(os.path.dirname(model_out), exist_ok=True)
    dump(clf, model_out)
    print('Model trained and saved to', model_out)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python train.py data.csv')
    else:
        train(sys.argv[1])
