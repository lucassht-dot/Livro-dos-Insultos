import urllib.request
import json

urls = {
    'be': 'https://raw.githubusercontent.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/master/be',
    'bg': 'https://raw.githubusercontent.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/master/bg'
}

for lang, url in urls.items():
    print(f"Baixando lista raw '{lang}' de {url}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')
            words = [line.strip().lower() for line in content.splitlines() if line.strip()]
            print(f"Sucesso! Encontradas {len(words)} palavras em '{lang}'.")
            print(f"Primeiras 10 palavras: {words[:10]}")
    except Exception as e:
        print(f"Erro ao baixar {lang}: {e}")
