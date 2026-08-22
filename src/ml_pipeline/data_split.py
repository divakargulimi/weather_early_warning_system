"""
Random Train-Test Split
"""

from sklearn.model_selection import train_test_split


def split_data(X, y):

    print("=" * 70)
    print("TRAIN TEST SPLIT")
    print("=" * 70)

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        shuffle=True,

    )

    print(f"Train Shape : {X_train.shape}")
    print(f"Test Shape  : {X_test.shape}")

    return X_train, X_test, y_train, y_test