# 🛡️ Secure-by-Design Serverless Link Shortener

> **Projet DevSecOps / Cloud Architecture**
> *Conçu par Nassime MOUNJI*

## 🎯 L'Objectif
Un réducteur de liens classique (type Bitly) stocke les URLs en clair dans une base de données. Ce projet est une preuve de concept (PoC) d'un réducteur de liens **Cloud-Native et hautement sécurisé**, conçu pour des environnements critiques (banque, santé, ESN).

## ⚙️ Architecture AWS & Stack Technique
* **Compute :** AWS Lambda (Python 3.10) - *Approche 100% Serverless*.
* **Stockage :** AWS S3 - *Utilisé comme un Vault (coffre-fort) d'objets*.
* **Sécurité & Cryptographie :** AWS KMS (Key Management Service).
* **Accès Éphémère :** Génération d'URLs S3 pré-signées valides uniquement 15 minutes.

## 🔒 Pourquoi "Secure-by-Design" ?
1. **Chiffrement Enveloppé :** L'URL d'origine est chiffrée par AWS KMS avant même d'être écrite sur le disque S3.
2. **Moindre Privilège :** Les utilisateurs finaux ne reçoivent pas un lien direct permanent, mais une `presigned_url` temporelle générée à la volée.
3. **Sans Serveur (Zero-Patching) :** L'utilisation de Lambda supprime le besoin de patcher des OS (EC2) contre les vulnérabilités système.
