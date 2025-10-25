import requests
import urllib.parse

# URL base para la API de enrutamiento
route_url = "https://graphhopper.com/api/1/route?"

key = "9af38cc7-b49f-4c7b-a167-f2f53e70a6d7"

def geocoding(location, key):
    """
    Función para geocodificar una ubicación (obtener lat/lng).
    """
    # Bucle para asegurar que la ubicación no esté vacía
    while location == "":
        # REQUISITO 1: Traducir texto
        location = input("La ubicación no puede estar vacía. Ingresa la ubicación nuevamente: ")
    
    geocode_url = "https://graphhopper.com/api/1/geocode?"
    
    # REQUISITO 4: Solicitar resultados en español (locale="es")
    url = geocode_url + urllib.parse.urlencode({
        "q": location, 
        "limit": "1", 
        "locale": "es",  
        "key": key
    })
    
    replydata = requests.get(url)
    json_data = replydata.json()
    json_status = replydata.status_code

    # Comprueba si la solicitud fue exitosa Y si arrojó resultados
    if json_status == 200 and len(json_data["hits"]) != 0:
        # Extraer datos del JSON
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]
        name = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        # .get() es más seguro que el acceso directo del documento
        country = json_data["hits"][0].get("country", "")
        state = json_data["hits"][0].get("state", "")
        
        # Formatear el nombre de la ubicación
        if len(state) != 0 and len(country) != 0:
            new_loc = f"{name}, {state}, {country}"
        elif len(state) != 0:
            new_loc = f"{name}, {country}"
        else:
            new_loc = name

        # REQUISITO 1: Traducir texto
        print(f"URL de Geocodificación para {new_loc} (Tipo: {value})\n{url}")
    
    else:
        # Manejo de errores
        lat = "null"
        lng = "null"
        new_loc = location
        # REQUISITO 1: Traducir texto
        if json_status != 200:
            # Usar .get() para evitar un KeyError si "message" no existe
            print(f"Estado API Geocode: {json_status}\nMensaje de error: {json_data.get('message', 'Error desconocido')}")
        else:
            print(f"Error: No se encontraron resultados para la ubicación: {location}")

    return json_status, lat, lng, new_loc

# --- Bucle Principal del Programa ---
while True:
    # REQUISITO 1: Traducir texto
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Perfiles de vehículo disponibles en Graphhopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    
    profile = ["car", "bike", "foot"]
    # REQUISITO 1: Traducir texto
    vehicle = input("Ingresa un perfil de vehículo de la lista (o 's'/'salir' para terminar): ")
    
    # REQUISITO 3: Implementar salida con "s" o "salir"
    if vehicle.lower() in ["s", "salir"]:
        break

    elif vehicle in profile:
        vehicle = vehicle
    else:
        # REQUISITO 1: Traducir texto
        print("No se ingresó un perfil válido. Usando 'car' por defecto.")
        vehicle = "car"

    # --- Obtener Ubicación de Inicio ---
    # REQUISITO 1: Traducir texto
    loc1 = input("Ubicación de inicio (o 's'/'salir' para terminar): ")
    
    # REQUISITO 3: Implementar salida con "s" o "salir"
    if loc1.lower() in ["s", "salir"]:
        break
    
    orig = geocoding(loc1, key)

    # --- Obtener Destino ---
    # REQUISITO 1: Traducir texto
    loc2 = input("Destino (o 's'/'salir' para terminar): ")
    
    # REQUISITO 3: Implementar salida con "s" o "salir"
    if loc2.lower() in ["s", "salir"]:
        break
        
    dest = geocoding(loc2, key)
    print("=================================================")

    # --- Calcular y Mostrar la Ruta ---
    # Comprobar que ambas geocodificaciones fueron exitosas
    if orig[0] == 200 and dest[0] == 200:
        
        # Formatear puntos de origen (op) y destino (dp)
        op = f"&point={orig[1]},{orig[2]}"
        dp = f"&point={dest[1]},{dest[2]}"
        
        # REQUISITO 4: Solicitar ruta en español (locale="es")
        paths_url = route_url + urllib.parse.urlencode({
            "key": key, 
            "vehicle": vehicle,
            "locale": "es"  # Pide la API en español
        }) + op + dp
        
        paths_status = requests.get(paths_url).status_code
        paths_data = requests.get(paths_url).json()
        
        # REQUISITO 1: Traducir texto
        print(f"Estado API de Ruta: {paths_status}\nURL de Ruta:\n{paths_url}")
        print("=================================================")
        # REQUISITO 1: Traducir texto
        print(f"Instrucciones desde {orig[3]} hasta {dest[3]} en {vehicle}")
        print("=================================================")
        
        if paths_status == 200:
            # Extraer datos de distancia y tiempo
            distancia_m = paths_data["paths"][0]["distance"]
            tiempo_ms = paths_data["paths"][0]["time"]
            
            # Conversiones
            millas = distancia_m / 1000.0 / 1.61
            km = distancia_m / 1000.0
            
            sec = int(tiempo_ms / 1000 % 60)
            minu = int(tiempo_ms / 1000 / 60 % 60)
            hr = int(tiempo_ms / 1000 / 60 / 60)
            
            # REQUISITO 1 y 2: Traducir y formatear a 2 decimales
            print(f"Distancia Total: {millas:.2f} millas / {km:.2f} km")
            # REQUISITO 1: Traducir texto
            print(f"Duración del Viaje: {hr:02d}:{minu:02d}:{sec:02d}")
            print("=============================================")
            
            # REQUISITO 4: Imprimir narrativa (ya viene en español)
            for instruccion in paths_data["paths"][0]["instructions"]:
                path = instruccion["text"]
                distance = instruccion["distance"]
                
                # REQUISITO 2: Formatear a 2 decimales
                dist_km = distance / 1000.0
                dist_millas = distance / 1000.0 / 1.61
                print(f"{path} ( {dist_km:.2f} km / {dist_millas:.2f} millas )")
            
            print("=============================================")
        
        else:
            # REQUISITO 1: Traducir texto
            # Usar .get() para evitar un KeyError
            print(f"Mensaje de error: {paths_data.get('message', 'Ruta no encontrada')}")
            print("*************************************************")

# REQUISITO 1 y 3: Mensaje de despedida
print("\nSaliendo del programa. ¡Hasta luego!")