import hashlib
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

MASTER_HASH = "240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9"

KEY_FILE = "cle.key"
SECRET_FILE = "secret.enc"


def verifier_mot_de_passe(saisie):
    hash_obj = hashlib.sha256(saisie.encode())
    hash_saisi = hash_obj.hexdigest()
    return hash_saisi == MASTER_HASH


def chiffrer_secret(texte_clair, cle):
    iv = os.urandom(16)

    padder = padding.PKCS7(128).padder()
    texte_padded = padder.update(texte_clair.encode()) + padder.finalize()
    
    cipher = Cipher(algorithms.AES(cle), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    
    texte_chiffre = encryptor.update(texte_padded) + encryptor.finalize()
   
    return iv + texte_chiffre


def dechiffrer_secret(donnees_chiffrees, cle):
    if len(donnees_chiffrees) < 16:
        return None

    iv = donnees_chiffrees[:16]
    texte_chiffre = donnees_chiffrees[16:]
    
    cipher = Cipher(algorithms.AES(cle), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    
    texte_padded = decryptor.update(texte_chiffre) + decryptor.finalize()
    
    unpadder = padding.PKCS7(128).unpadder()
    texte_clair_bytes = unpadder.update(texte_padded) + unpadder.finalize()
   
    return texte_clair_bytes.decode('utf-8')


# ====================== MENU PRINCIPAL ======================
if __name__ == "__main__":
    print("=== COFFRE-FORT NUMÉRIQUE ===")
    mdp = input("Entrez le mot de passe maître : ")
    
    if verifier_mot_de_passe(mdp):
        print("\n[+] Accès autorisé.")
        
        # Charger ou générer la clé AES
        if not os.path.exists(KEY_FILE):
            cle_aes = os.urandom(32)
            with open(KEY_FILE, "wb") as f:
                f.write(cle_aes)
        else:
            with open(KEY_FILE, "rb") as f:
                cle_aes = f.read()
        
        choix = input("Voulez-vous (1) Chiffrer un nouveau secret ou (2) Lire le secret actuel ? : ")
        
        if choix == "1":
            secret = input("Entrez la phrase secrète à protéger : ")
            donnees_enc = chiffrer_secret(secret, cle_aes)
            with open(SECRET_FILE, "wb") as f:
                f.write(donnees_enc)
            print("[+] Secret chiffré et sauvegardé avec succès dans secret.enc !")
            
        elif choix == "2":
            try:
                with open(SECRET_FILE, "rb") as f:
                    donnees = f.read()
                texte = dechiffrer_secret(donnees, cle_aes)
                if texte:
                    print(f"\n[🔓] Votre secret est : {texte}")
                else:
                    print("[-] Erreur lors du déchiffrement.")
            except FileNotFoundError:
                print("[-] Aucun secret trouvé. Veuillez d'abord en chiffrer un.")
        else:
            print("[-] Choix invalide.")
    else:
        print("[-] Accès refusé. Alerte intrusion !")
