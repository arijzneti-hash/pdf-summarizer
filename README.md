\# 📄✨ PDF Summarizer AI



> Résumez automatiquement vos documents PDF grâce à l'intelligence artificielle (LLaMA 3.3 70B via Groq)



!\[Python](https://img.shields.io/badge/Python-3.10+-blue)

!\[Streamlit](https://img.shields.io/badge/Streamlit-1.x-red)

!\[Groq](https://img.shields.io/badge/Groq-LLaMA\_3.3\_70B-green)

!\[License](https://img.shields.io/badge/License-MIT-yellow)



\---



\## 🎯 Description



\*\*PDF Summarizer AI\*\* est une application web interactive qui permet de :

\- 📤 Importer un fichier PDF

\- 🌍 Choisir la langue du résumé (français, anglais, arabe, espagnol)

\- 📝 Choisir le style du résumé (détaillé, court, académique, simplifié)

\- ✨ Générer automatiquement un résumé structuré grâce à un LLM

\- 💾 Télécharger le résumé en fichier texte



\---



\## 🤖 Modèle génératif utilisé



| Modèle | Fournisseur | Type |

|--------|-------------|------|

| \*\*LLaMA 3.3 70B Versatile\*\* | Groq API | LLM (Large Language Model) |



\---



\## 👥 Étudiants ayant réalisé le projet



| Nom complet | Année | Groupe |

|-------------|-------|--------|

| \*\*Zneti Arij\*\* | 2ème année | Groupe 2 |



\---



\## 🖼️ Captures d'écran



\### Interface principale

!\[Interface](screenshots/interface.png)



\### Résumé généré

!\[Résumé](screenshots/resultat.png)



\---



\## 🚀 Installation \& Lancement



\### Prérequis

\- Python 3.10+

\- Une clé API Groq gratuite → \[console.groq.com](https://console.groq.com)



\### Étapes



```bash

\# 1. Cloner le projet

git clone https://github.com/arijzneti-hash/pdf-summarizer.git

cd pdf-summarizer



\# 2. Créer l'environnement virtuel

python -m venv venv

venv\\Scripts\\activate  # Windows

\# source venv/bin/activate  # Mac/Linux



\# 3. Installer les dépendances

pip install -r requirements.txt



\# 4. Configurer la clé API

cp .env.example .env

\# Editer .env et ajouter ta clé GROQ\_API\_KEY



\# 5. Lancer l'application

streamlit run app.py

```



\---



\## 📁 Structure du projet



```

pdf-summarizer/

├── app.py               # Application principale Streamlit

├── requirements.txt     # Dépendances Python

├── .env                 # Clé API (non partagée sur GitHub)

├── .env.example         # Exemple de configuration

├── .gitignore           # Fichiers ignorés par Git

├── README.md            # Documentation

└── screenshots/         # Captures d'écran

&#x20;   ├── interface.png

&#x20;   └── resultat.png

```



\---



\## 📦 Dépendances



```

streamlit

groq

pymupdf

python-dotenv

```



\---



\## 🎥 Démonstration vidéo



👉 \[Voir la démo](https://drive.google.com/file/d/1cKXOlOeui5eIi84QJ-zhXWh2wOki7aKH/view?usp=drive\_link)



\---



\## 🔑 Configuration



Crée un fichier `.env` à la racine du projet :



```env

GROQ\_API\_KEY=gsk\_xxxxxxxxxxxxxxxx

```



\---



\## 📄 Licence



MIT License — libre d'utilisation et de modification.

