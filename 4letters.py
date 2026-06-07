import requests
import random
import string
import time
import sys

TOKEN = "TOKEN DU COMPTE"
FICHIER_RESULTAT = "4lettres_dispo.txt"

def generate_4_letter_name():
    """4l"""
    chars = string.ascii_lowercase
    return ''.join(random.choice(chars) for _ in range(4))

def check_discord_name(username):
    url = "https://discord.com/api/v9/users/@me/pomelo-attempt"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": TOKEN,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    data = {"username": username}
    
    try:
        response = requests.post(url, json=data, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            if not result.get("taken"):
                print(f"[✅] : {username}")
                with open(FICHIER_RESULTAT, "a") as f:
                    f.write(f"{username}\n")
                return True
            else:
                print(f"[❌] : {username}")
        
        elif response.status_code == 429:
            retry_after = response.json().get("retry_after", 60)
            print(f"\n[!] Rate limit : attente de {retry_after}s...")
            time.sleep(retry_after)
            
        elif response.status_code == 401:
            print("\n[!] Erreur : token invalide")
            sys.exit()
            
        else:
            print(f"(!) Erreur {response.status_code} pour {username}")
            
    except Exception as e:
        print(f"erreur reseau : {e}")
    
    return False

def run_infinity():
    print(f"4letters")
    print(f"Sauvegarde dans : {FICHIER_RESULTAT}")
    print("ctrl+c pour close\n")
    
    try:
        while True:
            name = generate_4_letter_name()
            check_discord_name(name)
            time.sleep(0.2) 
            
    except KeyboardInterrupt:
        print("\n script arreté")

if __name__ == "__main__":
    run_infinity()