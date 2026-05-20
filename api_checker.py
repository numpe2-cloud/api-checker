
import requests
import time

MAX_POKUSU = 3
PRODLEVA = 2
pocet_dobrych_url = 0
pocet_spatnych_url = 0
URL = ["https://api.github.com",
"https://www.anthropic.com",
"https://yourmomscience.com"]

def zkus_pripojit(url):
  for pokus in range(1, MAX_POKUSU + 1):
    try:
      odpoved = requests.get(url, timeout=5)
      odpoved.raise_for_status()
      print(f"Pokus {pokus}: OK")
      return True
      
    except requests.exceptions.Timeout as e:
      print("Timeout — server neodpověděl")
      if pokus < MAX_POKUSU:
        print(f"Čekám {PRODLEVA} sekund...")
        time.sleep(PRODLEVA)
            
    except requests.exceptions.ConnectionError as e:
      print("Chyba připojení — zkontroluj URL nebo síť")
      if pokus < MAX_POKUSU:
        print(f"Čekám {PRODLEVA} sekund...")
        time.sleep(PRODLEVA)
            
    except requests.exceptions.HTTPError as e:
      print(f"HTTP chyba: {e}")
      if pokus < MAX_POKUSU:
        print(f"Čekám {PRODLEVA} sekund...")
        time.sleep(PRODLEVA)
  return False

for url in URL:
  vysledek = zkus_pripojit(url)
  if vysledek:
    print(f"{url} - OK")
    pocet_dobrych_url = pocet_dobrych_url + 1
  else:
    print(f"{url} - SELHALO")
    pocet_spatnych_url = pocet_spatnych_url + 1

print(f"Počet aktivních URL je: {pocet_dobrych_url}")
print(f"Počet neaktivních URL je: {pocet_spatnych_url}")
