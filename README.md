Hola.

Mi nombre es Guillemo Palma.

Este proyecto es un script de Python para la VM DEVASC que calcula rutas de viaje utilizando la API de Graphhopper Directions.

El programa te pide un punto de inicio, un destino y un modo de transporte (auto, bicicleta o a pie). Luego, se conecta a la API para:



Geocodificar las ubicaciones (convertir nombres como "Washington, D.C." en coordenadas latitud/longitud).


Calcular la ruta entre esos puntos .

Finalmente, el script analiza la respuesta JSON de la API y te muestra un resumen del viaje en español, incluyendo la distancia total (con dos decimales), la duración estimada y las instrucciones paso a paso . El programa también te permite salir escribiendo "s" o "salir".
