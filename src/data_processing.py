from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_data(data_dir=DATA_DIR):
    """
    Carrega a base USA_Housing.csv.
    """
    data_dir = Path(data_dir)

    df = pd.read_csv(data_dir / "USA_Housing.csv")

    return df


def validate_data(df):
    """
    Executa validações básicas de qualidade dos dados.
    """
    missing_values = df.isnull().sum().sum()
    duplicated_rows = df.duplicated().sum()

    if missing_values > 0:
        raise ValueError(f"Foram encontrados {missing_values} valores ausentes.")

    if duplicated_rows > 0:
        raise ValueError(f"Foram encontrados {duplicated_rows} registros duplicados.")

    return True


def prepare_features(df):
    """
    Define as variáveis utilizadas pelo modelo final.

    A variável Avg. Area Number of Bedrooms foi removida
    após comparação entre o modelo completo e o reduzido.
    """
    features = [
        "Avg. Area Income",
        "Avg. Area House Age",
        "Avg. Area Number of Rooms",
        "Area Population",
    ]

    target = "Price"

    X = df[features].copy()
    y = df[target].copy()

    return X, y


def prepare_data(data_dir=DATA_DIR):
    """
    Executa o pipeline completo de preparação dos dados.
    """
    df = load_data(data_dir)

    validate_data(df)

    X, y = prepare_features(df)

    return df, X, y


if __name__ == "__main__":
    df, X, y = prepare_data()

    print("Base carregada:", df.shape)

    print("Variáveis explicativas:", X.shape)

    print("Variável alvo:", y.shape)

    print("Pipeline executado com sucesso.")
