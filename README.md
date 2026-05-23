# 🔐 Coffre-Fort Numérique

Un gestionnaire de secrets sécurisé développé en Python pour le TP de cryptographie.

## 🎯 Objectif du TP

Implémentation d'un coffre-fort numérique avec :
- Authentification par mot de passe haché (SHA-256)
- Chiffrement symétrique AES-256 CBC
- Gestion sécurisée des clés

## 🛠 Technologies utilisées

- **Python 3**
- `hashlib` → pour le hachage SHA-256
- `cryptography` → pour le chiffrement AES
- Gestion des fichiers binaires (.key et .enc)

## 📋 Fonctionnalités

- Vérification du mot de passe maître (`admin123`)
- Génération et chargement automatique d'une clé AES-256
- Chiffrement d'un secret
- Déchiffrement et affichage du secret
- Protection des fichiers sensibles via `.gitignore`

## 🚀 Comment utiliser

1. Cloner le repository
2. Installer les dépendances :
   ```bash
   pip install cryptography
