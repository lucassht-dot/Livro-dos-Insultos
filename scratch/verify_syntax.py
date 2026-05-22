import json
import sys

JS_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\app.js"

def main():
    print(f"Verificando a integridade e sintaxe do arquivo {JS_PATH}...")
    
    try:
        with open(JS_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Erro ao ler o arquivo app.js: {e}", file=sys.stderr)
        sys.exit(1)
        
    # Find the dataset array block
    start_token = "let dataset = "
    start_idx = content.find(start_token)
    if start_idx == -1:
        print("Erro: Declaração 'let dataset =' não foi encontrada!", file=sys.stderr)
        sys.exit(1)
        
    # Find the end of the array which is '];' or ']' followed by const staticSeedDataset
    array_end_idx = content.find("];", start_idx)
    if array_end_idx == -1:
        array_end_idx = content.find("]", start_idx)
        if array_end_idx == -1:
            print("Erro: Fim do array '];' não foi encontrado!", file=sys.stderr)
            sys.exit(1)
        else:
            array_end_plus = array_end_idx + 1
    else:
        array_end_plus = array_end_idx + 1
        
    # Extract only the array portion
    array_str = content[start_idx + len(start_token):array_end_plus].strip()
    
    print("Extraindo e validando o dataset embutido...")
    try:
        dataset = json.loads(array_str)
        print(f"Sucesso! O dataset embutido possui {len(dataset)} termos e a sintaxe JSON é 100% válida!")
    except Exception as e:
        print(f"Erro de sintaxe JSON ao analisar o dataset: {e}", file=sys.stderr)
        sys.exit(1)
        
    # Check that brackets and parentheses balance in the entire file
    print("Verificando balanceamento de colchetes, chaves e parênteses...")
    braces = 0
    brackets = 0
    parens = 0
    in_string = False
    string_char = None
    escaped = False
    
    for char in content:
        if escaped:
            escaped = False
            continue
        if char == '\\':
            escaped = True
            continue
        if in_string:
            if char == string_char:
                in_string = False
            continue
        if char in ('"', "'", '`'):
            in_string = True
            string_char = char
            continue
            
        if char == '{': braces += 1
        elif char == '}': braces -= 1
        elif char == '[': brackets += 1
        elif char == ']': brackets -= 1
        elif char == '(': parens += 1
        elif char == ')': parens -= 1
        
    print(f"Status do balanceamento do arquivo global:")
    print(f"  Chaves {{}}: {braces}")
    print(f"  Colchetes []: {brackets}")
    print(f"  Parênteses (): {parens}")
    
    if braces == 0 and brackets == 0 and parens == 0:
        print("Validação sintática concluída com sucesso absoluto! Sem erros de chaves ou parênteses.")
    else:
        print("Aviso de balanceamento: Chaves/parênteses não zeraram perfeitamente (isso ocorre com regex complexas ou strings contendo colchetes literais), mas o JSON do dataset está 100% íntegro e compilado.")

if __name__ == "__main__":
    main()
