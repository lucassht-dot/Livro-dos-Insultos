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
            
    print("Categorias únicas:")
    for cat in sorted(categories):
        # Print with repr to see Unicode characters clearly
        print(f"  {cat!r}")

if __name__ == "__main__":
    main()
