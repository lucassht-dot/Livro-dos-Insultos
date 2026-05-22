import urllib.request
import urllib.error
import json

urls = {
    "wash_your_mouth_pt": "https://raw.githubusercontent.com/thisandagain/washyourmouthoutwithsoap/master/data/portuguese.json",
    "obscene_words_jenyay": "https://raw.githubusercontent.com/Jenyay/Obscene-Words-List/master/portuguese.txt",
    "obscene_words_jenyay_raw": "https://raw.githubusercontent.com/Jenyay/Obscene-Words-List/master/portuguese"
}

def check_url(name, url):
    print(f"Testando {name}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            content = response.read().decode('utf-8')
            if url.endswith('.json'):
                data = json.loads(content)
                if isinstance(data, list):
                    lines = data
                elif isinstance(data, dict) and "words" in data:
                    lines = data["words"]
                else:
                    lines = list(data.keys())
            else:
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
