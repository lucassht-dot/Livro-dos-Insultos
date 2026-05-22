import csv
import os

CSV_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\dataset_moderacao_pt_br.csv"

def main():
    if not os.path.exists(CSV_PATH):
        print(f"Erro: {CSV_PATH} nao existe!")
        return

    counts = {}
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row["Categoria"]
            counts[cat] = counts.get(cat, 0) + 1

    print("Contagem de Categorias:")
    for cat, count in sorted(counts.items()):
        if not cat.startswith("Internacional"):
            print(f"  {cat}: {count}")

if __name__ == "__main__":
    main()
