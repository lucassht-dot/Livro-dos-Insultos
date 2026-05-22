import csv
import json
import os

CSV_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\dataset_moderacao_pt_br.csv"
JS_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\app.js"

def main():
    print("Iniciando compilação do dataset CSV para o app.js...")
    
    # 1. Read all terms from CSV
    dataset_list = []
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            dataset_list.append({
                "termo": row["Termo"].strip(),
                "categoria": row["Categoria"].strip(),
                "severidade": row["Severidade"].strip(),
                "explicacao": row["Explicacao"].strip(),
                "alternativa": row["Alternativa_Civilizada"].strip()
            })
            
    print(f"Total de {len(dataset_list)} termos lidos do CSV.")
    
    # 2. Read existing app.js to find the template boundaries
    with open(JS_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Find let dataset = [
    start_token = "let dataset = ["
    start_idx = content.find(start_token)
    if start_idx == -1:
        print("Erro: Não foi possível encontrar a declaração 'let dataset = [' no app.js!")
        return
        
    # Find the end of the array. The array ends at the transition:
    # ];
    # 
    # // Carregar estado persistido do localStorage se existir, senão usar semente inicial
    end_token = "// Carregar estado persistido do localStorage se existir, senão usar semente inicial"
    end_idx = content.find(end_token)
    if end_idx == -1:
        # Try finding backup statement instead if it was already updated
        end_token = "// Backup da semente estática para permitir resets e atualizações dinâmicas"
        end_idx = content.find(end_token)
        
    if end_idx == -1:
        print("Erro: Não foi possível encontrar o token de fim do dataset no app.js!")
        return
        
    # Find the closing ]; before the end_token
    array_end_idx = content.rfind("];", start_idx, end_idx)
    if array_end_idx == -1:
        # Check if it was saved as JSON dumps with no closing bracket at rfind
        array_end_idx = content.rfind("]", start_idx, end_idx)
        if array_end_idx == -1:
            print("Erro: Não foi possível encontrar o fechamento do array ']' ou '];'!")
            return
        else:
            array_end_plus = array_end_idx + 1
    else:
        array_end_plus = array_end_idx + 2
        
    # 3. Create the new JS code block
    # Convert dataset list to pretty printed JSON array
    json_array_str = json.dumps(dataset_list, ensure_ascii=False, indent=2)
    
    new_dataset_decl = f"let dataset = {json_array_str};\n\n// Backup da semente estática para permitir resets e atualizações dinâmicas\nconst staticSeedDataset = JSON.parse(JSON.stringify(dataset));\n\n"
    
    # 4. Construct the new file content
    header = content[:start_idx]
    footer = content[array_end_plus:] # Skip the '];' and everything up to the end is kept in the footer
    
    # Let's clean up footer prefix spacing
    footer = footer.lstrip()
    # Check if there is already a staticSeedDataset backup statement in the footer, if so skip it
    static_seed_token = "const staticSeedDataset = JSON.parse(JSON.stringify(dataset));"
    if static_seed_token in footer:
        # We need to remove it from the footer to avoid duplicate declarations
        footer = footer.replace(static_seed_token, "").lstrip()
        
    new_content = header + new_dataset_decl + footer
    
    # 5. Write the compiled content back to app.js
    print(f"Gravando arquivo app.js compilado com {len(dataset_list)} termos...")
    with open(JS_PATH, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Compilação concluída com sucesso!")

if __name__ == "__main__":
    main()
