JS_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\app.js"
OUTPUT_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\scratch\app_code_only.js"

def main():
    print(f"Lendo {JS_PATH}...")
    with open(JS_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the end of the huge array
    start_token = "let dataset = "
    start_idx = content.find(start_token)
    if start_idx == -1:
        print("Erro: let dataset nao encontrado!")
        return

    end_idx = content.find("];", start_idx)
    if end_idx == -1:
        # Try bracket end
        end_idx = content.find("]", start_idx)
        if end_idx == -1:
            print("Erro: Fim do array ]; nao encontrado!")
            return
        else:
            array_end_plus = end_idx + 1
    else:
        array_end_plus = end_idx + 2

    # Extract header (before dataset) and footer (after dataset)
    header = content[:start_idx]
    footer = content[array_end_plus:]

    print(f"Header: {len(header)} caracteres.")
    print(f"Footer: {len(footer)} caracteres.")

    # Write code parts to temporary file for visual inspection
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write("// === HEADER ===\n")
        f.write(header)
        f.write("\n\n// === FOOTER ===\n")
        f.write(footer)

    print(f"Gravou codigo isolado em {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
