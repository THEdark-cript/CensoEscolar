import pandas as pd
import json
import os

INPUT_FILE = "data/censo_escolar_2024.csv"
OUTPUT_FILE = "output/ies_nordeste.json"

def gerar_json():
    df = pd.read_csv(INPUT_FILE, sep=";", encoding="latin1", low_memory=False)
    df_nordeste = df[df["NO_REGIAO"] == "Nordeste"]

    cols = [
        "CO_ENTIDADE","NO_UF","SG_UF","CO_UF","NO_MUNICIPIO","CO_MUNICIPIO",
        "NO_MESORREGIAO","CO_MESORREGIAO","NO_MICRORREGIAO","CO_MICRORREGIAO",
        "NU_ANO_CENSO","NO_REGIAO","CO_REGIAO",
        "QT_MAT_BAS","QT_MAT_INF","QT_MAT_FUND","QT_MAT_MED",
        "QT_MAT_PROF","QT_MAT_EJA","QT_MAT_ESP"
    ]
    df_nordeste = df_nordeste[cols]

    df_nordeste["TOTAL_MATRICULAS"] = (
        df_nordeste["QT_MAT_BAS"] + df_nordeste["QT_MAT_INF"] +
        df_nordeste["QT_MAT_FUND"] + df_nordeste["QT_MAT_MED"] +
        df_nordeste["QT_MAT_PROF"] + df_nordeste["QT_MAT_EJA"] +
        df_nordeste["QT_MAT_ESP"]
    )

    df_nordeste = df_nordeste.sort_values(by="TOTAL_MATRICULAS", ascending=False)
    json_data = df_nordeste.to_dict(orient="records")

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(json_data, f, ensure_ascii=False, indent=4)

    print(f" Arquivo JSON gerado em {OUTPUT_FILE}")

if __name__ == "__main__":
    gerar_json()
