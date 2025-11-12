
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib, argparse

def generate(n=2000, seed=42):
    rng = np.random.RandomState(seed)
    temp = rng.normal(40, 8, size=n)
    vib = rng.normal(0.1, 0.05, size=n)
    # create failure label: higher temp + higher vibration -> more likely failure
    prob = 1 / (1 + np.exp(-0.15*(temp-45) - 12*(vib-0.15)))
    y = rng.binomial(1, prob)
    df = pd.DataFrame({'temperature': temp, 'vibration': vib, 'failure': y})
    return df

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='model.joblib')
    args = parser.parse_args()
    df = generate()
    X = df[['temperature','vibration']]
    y = df['failure']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    print(classification_report(y_test, preds))
    joblib.dump(clf, args.output)
    print('Saved model to', args.output)
