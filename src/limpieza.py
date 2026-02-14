import pandas as pd


def limpiar_valor(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convierte la columna 'Valor' de string con formato monetario
    a número float.
    """
    df2 = df.copy()

    df2["Valor"] = (
        df2["Valor"]
        .str.replace("$", "", regex=False)
        .str.replace(" ", "", regex=False)
        .str.replace(".", "", regex=False)
        .astype(float)
    )

    return df2


def eliminar_columnas_innecesarias(df: pd.DataFrame) -> pd.DataFrame:
    """
    Elimina columnas que no se usarán para el modelo.
    """
    return df.drop(columns=["Descripcion"])


def limpiar_upz(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rellena valores nulos en la columna UPZ.
    """
    df2 = df.copy()
    df2["UPZ"] = df2["UPZ"].fillna("Sin UPZ")
    return df2
