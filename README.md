Projet IoT – Simulation Capteur Python avec Ubidots

Auteur : Asma Maalej et Mariem Jmal
Date : 2025-11-19

Description
    Ce projet simule un capteur IoT en Python qui envoie des données de température et d’humidité vers la plateforme Ubidots. Il inclut également une commande descendante (downlink) permettant d’activer ou de désactiver l’envoi de données via un widget switch dans le dashboard Ubidots.

Prérequis
    Python 3.10+ installé sur Windows
    Compte Ubidots (Industrial ou STEM)
    Connexion Internet active

Installation
    Créer le dossier du projet et un environnement virtuel :

        mkdir demo_ubidots
        cd demo_ubidots
        python -m venv venv
        .\venv\Scripts\activate
        pip install requests python-dotenv


    Créer un fichier .env à la racine du projet avec vos variables Ubidots :

        UBIDOTS_TOKEN=ton_token_ici
        DEVICE_LABEL=my_virtual_device
        UBIDOTS_BASE=https://industrial.api.ubidots.com/api/v1.6
        COMMAND_VAR_ID=id_variable_command

    Important : ne pas partager ce fichier publiquement.

Structure du projet
demo_ubidots/
├── venv/                 # Environnement virtuel Python
├── sensor.py             # Script principal
├── .env                  # Variables d'environnement (à créer)
└── README.md             # Ce fichier

Utilisation

    Activer l’environnement virtuel :

        .\venv\Scripts\activate


    Lancer le script Python :

        python sensor.py

    Le script simule des lectures de température et humidité.
    Les valeurs sont envoyées vers Ubidots toutes les 5 secondes.
    La variable command dans Ubidots permet d’activer ou de suspendre l’envoi de données :

    1 → envoi activé
    0 → envoi suspendu (freeze)

Configuration Ubidots
Vérifier que le device my_virtual_device contient les variables temperature et humidity.
Créer un dashboard et ajouter les widgets suivants :
    Thermometer → temperature
    Gauge → humidity
    Line Charts → temperature et humidity
    Switch → lier à command (ON = 1, OFF = 0)

Fonctionnement
    Le script envoie régulièrement les données simulées vers Ubidots.
    Le switch Ubidots contrôle l’envoi via la variable command.
    Les valeurs sont visibles en temps réel sur le dashboard.

Remarques
    Les données du capteur sont simulées.
    Le projet est reproductible sur Windows avec Python 3.10+.
    Ne jamais partager le token Ubidots publiquement.