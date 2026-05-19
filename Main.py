import input_module
import request
from time import sleep
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor,wait

  # 1- Añadir error de que si la url del clip es igual a la anterior, la salteo. Tendría que serializar el programa
  # 2- El único tema es que son de 25 segundos en general, pero a veces hay algunos de 45 o 60.
  # 3- Debo ver el tema que me descarga en la cámara que no quiero, que el usuario diga que cámara usar
# Accessed via VM

def handle_done(response):
    try:
        res = response.result()
    except Exception as e:
        print("Download failed:", e)
        return
    if res == 401:
        print("TOKEN ERROR")


if __name__ == '__main__':

  input_tuple = input_module.user_input()
  first = input_tuple[0]
  second = input_tuple[1]
  number_of_clips = int((second - first)/25000)
  token = input("Input your token: ")
  camara = input_module.select_camera()

  # Comparar las request de las 4 camaras para ver donde puedo especificar que cámara en mi función get o post.
  with ThreadPoolExecutor(max_workers=5) as executor:
    for i in range(number_of_clips):
      # Los nombres son dinámicos con el tiempo aproximadamente
      moment = datetime.fromtimestamp(first/1000+i*25-3600*3).strftime('%Y-%m-%d %H:%M:%S') 

      print(f"Downloading {i} clip")
      response = executor.submit(request.get_request, token, first, second, moment, camara)
      response.add_done_callback(handle_done)


  print("IT HAS FINISHED")