import input_module
import request
from time import sleep
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor


# Accessed via VM
if __name__ == '__main__':

  input_tuple = input_module.user_input()
  first = input_tuple[0]
  second = input_tuple[1]
  number_of_clips = int((second - first)/25000)

  token = input("Enter your token: ")
  # Añadir error de que si la url del clip es igual a la anterior, la salteo
  # Podría hacer que los saltos sean de 10 segundos para tener mejor manejo de errores.
  # El único tema es que son de 25 segundos en general, pero a veces hay algunos de 45 o 60.

  # No se si conviene usar un mutex lock, ya que no creo que los procesos tengan una condición de carrrea
  with ThreadPoolExecutor(max_workers=5) as executor:
    for i in range(number_of_clips):
      # Los nombres son dinámicos con el tiempo aproximadamente
      moment = datetime.fromtimestamp(first/1000+i*25).strftime('%Y-%m-%d %H:%M:%S') 
      print(f"Downloading {i} clip")
      executor.submit(request.get_request, token,first,second,moment)
  print("IT HAS FINISHED")