import urllib.request
import urllib.error

url = "https://raw.githubusercontent.com/Pouper-com-br/palavroes_list/master/palavroes.txt"

def main():
    print(f"Testando Pouper-com-br/palavroes_list...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            content = response.read().decode('utf-8')
            lines = [l.strip() for l in content.split('\n') if l.strip()]
            print(f"  [SUCESSO] Status: {response.status}, Palavras encontradas: {len(lines)}")
            print(f"  [Amostra]: {lines[:20]}")
            return lines
    except urllib.error.HTTPError as e:
        print(f"  [FALHA] HTTPError: {e.code}")
    except Exception as e:
        print(f"  [FALHA] Erro: {e}")
    return None

if __name__ == "__main__":
    main()
