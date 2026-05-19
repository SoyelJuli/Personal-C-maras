import requests
import ffmpeg
from datetime import datetime
import time
import random

def post_request(token: str,begin: int, end: int, camara: str):
  camaras_t = {"Cochera-T": "E4AAECB9C06E","Frente-T": "E4AAECB9A86C"}
  camaras_m ={"Quincho": "E4AAECBB1ADA","Cochera-M":"E4AAECBB3135"}

  if camara in camaras_m.values():
    format = "mp4"

  elif camara in camaras_t.values():
    format = "dash"

  time.sleep(random.randint(0,3))
  post_request = requests.post('https://web.smarthome.personal.com.ar/bffapi/smart-home/hualai/device/get-replay-url',
                              headers= {'sec-ch-ua-platform': '"Windows"',
                                        'Referer': "https://web.smarthome.personal.com.ar/actividad?fecha=1779073200000",
                                        'H-AccessToken': token,
                                        'sec-ch-ua': '"Chromium";v="148",'
                                        ' "Google Chrome";v="148", "Not/A)Brand";v="99"',
                                        'sec-ch-ua-mobile': '?0',
                                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
                                        'DNT': '1',
                                        'Content-Type': 'application/json'},
                              json={"device_mac":camara,
                                    "beginTimeStamp":begin,
                                    "format": format,
                                    "endTimeStamp":end,
                                    "request_id":"SH|# web|4.9|0034y00002czT7rAAE|web_a8d9dc90-33e8-462a-a408-a3993fbd28fd|75267156-d119-4c93-a5bf-5add9369bf06",
                                    "terminal_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd","phone_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd"})
  return post_request


def write_log(date:str):
  with open("log.txt", "a") as f:
    f.write(f"Date: {date}\n")

def get_request(token: str, begin: int, end: int, date: str, camara: str):
  # 1- TERMINADO ----------- Podría añadir un argumento más para que sea el nombre del archivo a guardar
  # 2- EN PROGRESO --------- Debería añadir los casos de los diferentes códigos.
    # Por ahora detuve el programa completo, pero debería poder detenerlo, un input del token y que siga.
  # 3- Debería añadir un bloque try except. ¿Que errores puedo capturar?
  # 4- TERMINADO ----------- Añadir caso en que se descarga una parte del clip y luego se corta (ffmpeg.Error) y anotarlo en un log.
  # 5- Espero 5 segundos y vuelvo a intentar descargar este mismo clip. Si falla 3 veces seguidas, recién ahí lo abandono y lo anoto en un log.

  try:
    response = post_request(token, begin, end, camara)
    json = response.json()
  except Exception as e:
    write_log(f"JSON/HTTP error at {date}: {e}")
    return {'error': 'http_or_json_error'}
  
  if json['message'] == "Too Early":
    i = 1
    while json['message'] == "Too Early" and i !=3:
      time.sleep(10*i)
      try:
        response = post_request(token, begin, end, camara)
        json = response.json()
      except Exception as e:
        write_log(f"JSON/HTTP error at {date}: {e}")
        return {'error': 'http_or_json_error'}
      write_log(f"Retry number {i} for {date}")
      i+=1
      if i == 3:
        return
  
  if json['message'] == "Unauthorized":
    print("Unauthorized")
    return
  elif json["code"] == "MISSING_REPLAY_URL":
    print(f"MISSING_REPLAY_URL for {date}")
    return
  
  video_url = json['data']['play_url']
  
  try:
    ffmpeg.input(video_url,threads=8).output(f"../videos/{date}.mkv", vcodec="copy", acodec="copy").overwrite_output().run(quiet=True)
    write_log(date)
    print(f"Downloading {date} clip")
  except Exception as e:
    write_log(f"ffmpeg error at {date}: {e}")
    return {'error': 'ffmpeg_failed'}
  