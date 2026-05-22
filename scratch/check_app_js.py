import json
import re

JS_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\app.js"

def main():
    print(f"Lendo {JS_PATH}...")
    with open(JS_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the dataset array
    start_token = "let dataset = "
    start_idx = content.find(start_token)
    if start_idx == -1:
        print("Erro: let dataset nao encontrado!")
        return

    end_idx = content.find("];", start_idx)
    if end_idx == -1:
        print("Erro: Fim do array ]; nao encontrado!")
        return

    array_str = content[start_idx + len(start_token):end_idx + 1].strip()
    try:
        dataset = json.loads(array_str)
        print(f"Dataset embutido carregado com {len(dataset)} termos.")
    except Exception as e:
        print(f"Erro ao decodificar JSON: {e}")
        return

    pt_categories = set()
    for item in dataset:
        cat = item.get("categoria", "")
        if cat.startswith("PT-BR") or cat.startswith("PT-PT"):
            pt_categories.add(cat)

    print("Categorias PT-BR/PT-PT no app.js:")
    for cat in sorted(pt_categories):
        print(f"  {cat}")

    # Check if there's any filter-language references
    print("\nReferencias a 'pt-br' ou 'pt-pt' em renderTable:")
    # Look for renderTable definition
    render_start = content.find("function renderTable() {")
    if render_start != -1:
        render_end = content.find("function escapeHtml", render_start)
        if render_end != -1:
            render_code = content[render_start:render_end]
            for line in render_code.split("\n"):
                if "pt-br" in line.lower() or "pt-pt" in line.lower() or "languageFilter" in line:
                    print(f"  {line.strip()}")

if __name__ == "__main__":
    main()
