import input_module
import request
from multiprocessing import Process
from time import sleep
from datetime import datetime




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
  for i in range(number_of_clips):
    moment = datetime.fromtimestamp(first+i*25).strftime('%Y-%m-%d %H:%M:%S') # Los nombres son dinámicos con el tiempo aproximadamente
    process = Process(target=request.get_request, args=(token, first, second, moment))
    process.daemon = True
    process.start()
    sleep(2)

