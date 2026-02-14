import pandas as pd
from src.limpieza import (
    limpiar_valor,
    eliminar_columnas_innecesarias,
    limpiar_upz,
)


def main() -> None:
    # Cargar dataset
    df = pd.read_csv("data/inmuebles_bogota.csv")

    print("Datos originales:")
    print(df.head())
    print("\nInformación original:")
    print(df.info())

    # Aplicar limpieza
    df = limpiar_valor(df)
    df = eliminar_columnas_innecesarias(df)
    df = limpiar_upz(df)

    print("\nDatos después de limpieza:")
    print(df.head())
    print("\nInformación después de limpieza:")
    print(df.info())


if __name__ == "__main__":
    main()
