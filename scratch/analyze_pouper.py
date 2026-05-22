import urllib.request

url = "https://raw.githubusercontent.com/Pouper-com-br/palavroes_list/master/palavroes.txt"

def main():
    print(f"Downloading Pouper list...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            content = response.read().decode('utf-8')
            lines = [l.strip().lower() for l in content.split('\n') if l.strip()]
            print(f"Total lines: {len(lines)}")
            print("\nLines 20 to 100:")
            for i, term in enumerate(sorted(lines)[20:100], start=20):
                print(f"  {i}: {term}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
