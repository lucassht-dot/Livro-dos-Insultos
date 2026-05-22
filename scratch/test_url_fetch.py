import urllib.request
import urllib.error

urls = {
    "mztg_palavroes": "https://raw.githubusercontent.com/mztg/mztg/master/classified/PT-BR/palavroes.txt",
    "dunossauro_detox_main": "https://raw.githubusercontent.com/dunossauro/chat-detox/main/palavras.txt",
    "dunossauro_detox_master": "https://raw.githubusercontent.com/dunossauro/chat-detox/master/palavras.txt",
    "kyriosdata_palavrao_main_data": "https://raw.githubusercontent.com/kyriosdata/palavrao/main/data/palavroes.txt",
    "kyriosdata_palavrao_master_data": "https://raw.githubusercontent.com/kyriosdata/palavrao/master/data/palavroes.txt",
    "kyriosdata_palavrao_main": "https://raw.githubusercontent.com/kyriosdata/palavrao/main/palavroes.txt",
    "kyriosdata_palavrao_master": "https://raw.githubusercontent.com/kyriosdata/palavrao/master/palavroes.txt",
    "thiago_badwords_master": "https://raw.githubusercontent.com/ThiagoBussola/bad-words-brasil/master/lib/bad-words.txt",
    "thiago_badwords_words": "https://raw.githubusercontent.com/ThiagoBussola/bad-words-brasil/master/words.txt",
    "thiago_badwords_main": "https://raw.githubusercontent.com/ThiagoBussola/bad-words-brasil/main/words.txt"
}

def check_url(name, url):
    print(f"Testando {name}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            content = response.read().decode('utf-8')
            lines = [l.strip() for l in content.split('\n') if l.strip()]
            print(f"  [SUCESSO] Status: {response.status}, Palavras encontradas: {len(lines)}")
            print(f"  [Amostra]: {lines[:10]}")
            return lines
    except urllib.error.HTTPError as e:
        print(f"  [FALHA] HTTPError: {e.code}")
    except Exception as e:
        print(f"  [FALHA] Erro: {e}")
    return None

def main():
    results = {}
    for name, url in urls.items():
        res = check_url(name, url)
        if res:
            results[name] = res

if __name__ == "__main__":
    main()
