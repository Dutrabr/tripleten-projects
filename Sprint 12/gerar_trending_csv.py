import glob
import pandas as pd

arquivos = sorted(glob.glob("*.xlsx"))
if not arquivos:
    raise SystemExit("❌ Não encontrei nenhum .xlsx nessa pasta. Rode: ls ou find . -iname '*.xlsx'")

xlsx = arquivos[0]
print(f"📄 Lendo: {xlsx}")

df = pd.read_excel(xlsx)
df.columns = [str(c).strip() for c in df.columns]

colunas_necessarias = {"region", "trending_date", "category_title", "videos_count"}
if not colunas_necessarias.issubset(set(df.columns)):
    print("⚠️ Colunas encontradas:", list(df.columns))
    raise SystemExit("❌ Seu Excel não tem as colunas esperadas: region, trending_date, category_title, videos_count.")

df["trending_date"] = pd.to_datetime(df["trending_date"], errors="coerce")

if "record_id" not in df.columns:
    df.insert(0, "record_id", range(1, len(df) + 1))

df = df[["record_id", "region", "trending_date", "category_title", "videos_count"]]
df.to_csv("trending_by_time.csv", index=False)

print("✅ Gerado: trending_by_time.csv")
print(df.head())
