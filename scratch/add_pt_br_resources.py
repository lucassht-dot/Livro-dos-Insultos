import csv
import os
import urllib.request

CSV_PATH = r"c:\Users\lucas.costa\Documents\ZxChopper\LIVRO DOS INSULTOS\dataset_moderacao_pt_br.csv"

# Repository URLs
DUNOSSAURO_URL = "https://raw.githubusercontent.com/dunossauro/chat-detox/main/palavras.txt"
POUPER_URL = "https://raw.githubusercontent.com/Pouper-com-br/palavroes_list/master/palavroes.txt"

# Blacklist of star names, moons, and other non-offensive space terms found in Pouper's list
SPACE_BLACKLIST = {
    "achird", "achernar", "algenib", "algieba", "alnilam", "aoede", "autonoe", "bios",
    "algebar", "alcyone", "aludra", "alula", "alrami", "alula borealis", "alula australis"
}

def clean_term(term):
    t = term.strip().lower()
    # Replace common typo noise or trailing punctuation if any
    t = t.replace(",", "").replace(".", "").replace(";", "")
    return t

def classify_new_term(term):
    t = term
    
    # 1. Homophobia / Hate Speech
    hate_keywords = ["bicha", "baitola", "boiola", "viado", "veado", "sapatão", "sapatao"]
    if any(k in t for k in hate_keywords):
        return "PT-BR - Homofobia/Hate Speech", "Extrema", "Termo pejorativo ou discriminatório contra orientação sexual.", "Usar linguagem inclusiva e respeitosa"
        
    # 2. Obscenity
    obscenity_keywords = [
        "ceta", "cu", "pau", "pinto", "boceta", "obsc", "foda", "fode", "goza", 
        "boquet", "chupa", "mama", "xana", "xereca", "colho", "esporr", "rab", 
        "anus", "ânus", "fecal", "merda", "cagar", "caga"
    ]
    if any(k in t for k in obscenity_keywords) or t == "cu":
        return "PT-BR - Obscenidade", "Extrema", "Termo vulgar ou obsceno referente a anatomia sexual ou escatologia.", "Substituir por terminologia técnica ou evitar"

    # 3. Obscenidade Grave
    grave_keywords = ["puta", "pario", "pariu", "arromb", "filho", "cabrao", "corno", "bastardo", "foda-se"]
    if any(k in t for k in grave_keywords):
        return "PT-BR - Obscenidade Grave", "Alta", "Expressão de baixo calão muito ofensiva ou xingamento grave.", "Evitar o uso e manter a civilidade"

    # 4. Verbal Aggression / Insults
    aggression_keywords = [
        "babaca", "burro", "idiota", "imbecil", "retard", "otario", "otário", 
        "besta", "abest", "asquer", "carater", "insul", "canalha", "safad"
    ]
    if any(k in t for k in aggression_keywords):
        return "PT-BR - Agressão Verbal", "Alta", "Termo ofensivo proferido com intenção de insultar ou rebaixar outra pessoa.", "Usar feedback construtivo e cortês"

    # 5. Vulgarity / Venting
    vulgarity_keywords = ["bosta", "porra", "caralho", "cacete", "peid", "saco", "sacan"]
    if any(k in t for k in vulgarity_keywords):
        return "PT-BR - Vulgaridade/Desabafo", "Média", "Termo chulo usado de forma expressiva para desabafo ou ênfase.", "Substituir por palavras neutras de exclamação"
        
    # 6. Default to Colloquial
    return "PT-BR - Coloquial", "Média", "Gíria informal de tom áspero ou rude para moderação de chat.", "Expressar-se de modo formal e polido"

def fetch_list(url, name):
    print(f"Baixando lista '{name}' de: {url}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=8) as response:
            content = response.read().decode('utf-8')
            terms = []
            for line in content.split('\n'):
                cleaned = clean_term(line)
                if cleaned:
                    # Filter noise: terms shorter than 2 chars (except cu)
                    if len(cleaned) < 2 and cleaned != "cu":
                        continue
                    # Filter space blacklist
                    if cleaned in SPACE_BLACKLIST:
                        continue
                    # Skip terms with random numbers or non-alphabetic noise
                    if any(char.isdigit() for char in cleaned):
                        continue
                    terms.append(cleaned)
            print(f"  [OK] Encontrados {len(terms)} termos qualificados em '{name}'.")
            return terms
    except Exception as e:
        print(f"  [ERRO] Falha ao baixar lista '{name}': {e}")
        return []

def main():
    if not os.path.exists(CSV_PATH):
        print(f"Erro: CSV em {CSV_PATH} não existe!")
        return

    # 1. Fetch both lists
    detox_terms = fetch_list(DUNOSSAURO_URL, "dunossauro/chat-detox")
    pouper_terms = fetch_list(POUPER_URL, "Pouper-com-br/palavroes_list")
    
    merged_new_terms = list(set(detox_terms + pouper_terms))
    print(f"Total de {len(merged_new_terms)} termos únicos mesclados das duas novas fontes.")

    # 2. Read existing CSV dataset
    existing_terms = set()
    existing_rows = []
    
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if not row:
                continue
            existing_rows.append(row)
            # Store lowercase for case-insensitive duplicate check
            existing_terms.add(row[0].strip().lower())
            
    print(f"Base de dados atual contém {len(existing_rows)} registros únicos.")

    # 3. Add only non-existing terms
    added_count = 0
    new_rows = []
    
    for term in sorted(merged_new_terms):
        if term not in existing_terms:
            category, severity, explanation, alternative = classify_new_term(term)
            # Capitalize terms nicely if needed, or keep lowercase as standard
            new_rows.append([term, category, severity, explanation, alternative])
            existing_terms.add(term)
            added_count += 1

    print(f"Total de {added_count} novos termos PT-BR qualificados para inserção (descartados duplicados).")

    # 4. Write back to CSV
    if added_count > 0:
        all_rows = existing_rows + new_rows
        # Sort all rows by Term so they remain alphabetical
        all_rows.sort(key=lambda r: r[0])
        
        print(f"Gravando base de dados estendida em {CSV_PATH} com {len(all_rows)} termos...")
        with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(all_rows)
        print("CSV atualizado com sucesso!")
    else:
        print("Nenhum termo novo a ser adicionado no CSV.")

if __name__ == "__main__":
    main()
