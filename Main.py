import pandas as pd
import json
import os

INPUT_FILE = "data/censo_escolar_2024.csv"
OUT_ALL = "output/ies_paraiba.json"
OUT_TOP3 = "output/ies_paraiba_top3.json"

def gerar_json():
    df = pd.read_csv(INPUT_FILE, sep=";", encoding="latin1", low_memory=False)
    df = df[df["NO_UF"] == "Paraíba"]

    cols = [
        "NO_ENTIDADE","CO_ENTIDADE","NO_UF","SG_UF","CO_UF",
        "NO_MUNICIPIO","CO_MUNICIPIO",
        "NO_MESORREGIAO","CO_MESORREGIAO",
        "NO_MICRORREGIAO","CO_MICRORREGIAO",
        "NU_ANO_CENSO","NO_REGIAO","CO_REGIAO",
        "QT_MAT_BAS","QT_MAT_INF","QT_MAT_FUND","QT_MAT_MED",
        "QT_MAT_PROF","QT_MAT_EJA","QT_MAT_ESP"
    ]
    df = df[cols]

    df["TOTAL_MATRICULAS"] = (
        df["QT_MAT_BAS"] + df["QT_MAT_INF"] + df["QT_MAT_FUND"] +
        df["QT_MAT_MED"] + df["QT_MAT_PROF"] + df["QT_MAT_EJA"] + df["QT_MAT_ESP"]
    )

    df = df.sort_values(by="TOTAL_MATRICULAS", ascending=False)

    os.makedirs("output", exist_ok=True)

    
    with open(OUT_ALL, "w", encoding="utf-8") as f:
        json.dump(df.to_dict(orient="records"), f, ensure_ascii=False, indent=4)

    
    top3 = df.head(3)
    with open(OUT_TOP3, "w", encoding="utf-8") as f:
        json.dump(top3.to_dict(orient="records"), f, ensure_ascii=False, indent=4)

    print(f"✅ Arquivos gerados:\n- {OUT_ALL} (todas as IEs da Paraíba)\n- {OUT_TOP3} (Top 3 IEs da Paraíba)")

if __name__ == "__main__":
    gerar_json()
