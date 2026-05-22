import csv
import os

CSV_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\dataset_moderacao_pt_br.csv"

def main():
    if not os.path.exists(CSV_PATH):
        print("Erro: CSV nao existe")
        return
        
    categories = set()
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            categories.add(row["Categoria"].strip())
            
    print("Clean unique sub-categories:")
    clean_cats = set()
    for cat in categories:
        if cat.startswith("Internacional - "):
            continue
        clean_cat = cat
        if clean_cat.startswith("PT-BR - "): clean_cat = clean_cat[8:]
        elif clean_cat.startswith("PT-PT - "): clean_cat = clean_cat[8:]
        elif clean_cat.startswith("PT-BR/PT-PT - "): clean_cat = clean_cat[14:]
        clean_cats.add(clean_cat)
        
    for c in sorted(clean_cats):
        print(f"  {c}")

if __name__ == "__main__":
    main()
