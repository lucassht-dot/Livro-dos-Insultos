import urllib.request

url = "https://raw.githubusercontent.com/dunossauro/chat-detox/main/palavras.txt"

def main():
    print(f"Downloading from {url}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            raw_data = response.read()
            
            # Try UTF-8 first
            try:
                content = raw_data.decode('utf-8')
                print("Decoded as UTF-8 successfully.")
            except UnicodeDecodeError:
                # Fallback to Latin-1
                content = raw_data.decode('latin-1')
                print("Decoded as Latin-1 successfully.")
                
            lines = [l.strip().lower() for l in content.split('\n') if l.strip()]
            print(f"Total terms loaded: {len(lines)}")
            print("\nFirst 40 terms:")
            for term in sorted(lines)[:40]:
                print(f"  {term}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
