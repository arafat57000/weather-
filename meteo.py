import requests

API_KEY = "b65e6692f38c5e5c1b67122f7277b684"  # Remplace par ta clé API OpenWeatherMap
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def afficher_meteo(ville):
    params = {
        "q": ville,
        "appid": API_KEY,
        "units": "metric",  # Celsius
        "lang": "fr"
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()

        nom_ville      = data["name"]
        pays           = data["sys"]["country"]
        temperature    = data["main"]["temp"]
        ressenti       = data["main"]["feels_like"]
        humidite       = data["main"]["humidity"]
        description    = data["weather"][0]["description"]
        vent           = data["wind"]["speed"]

        print("\n" + "="*40)
        print(f"  Météo de {nom_ville} ({pays})")
        print("="*40)
        print(f"  🌡️  Température  : {temperature}°C")
        print(f"  🤔  Ressenti     : {ressenti}°C")
        print(f"  💧  Humidité     : {humidite}%")
        print(f"  🌬️  Vent         : {vent} m/s")
        print(f"  🌤️  Conditions   : {description.capitalize()}")
        print("="*40 + "\n")

    elif response.status_code == 404:
        print(f"\n❌ Ville '{ville}' introuvable. Vérifie l'orthographe.\n")
    else:
        print(f"\n❌ Erreur : {response.status_code}\n")


def main():
    print("\n🌍 Application Météo en temps réel")
    print("------------------------------------")

    while True:
        ville = input("Entrez une ville (ou 'quitter' pour quitter) : ").strip()

        if ville.lower() == "quitter":
            print("\n👋 Au revoir !\n")
            break

        if ville == "":
            print("⚠️  Veuillez entrer un nom de ville.\n")
            continue

        afficher_meteo(ville)


if __name__ == "__main__":
    main()