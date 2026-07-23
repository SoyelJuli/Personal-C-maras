# Descargador de Videos - Cámaras de Personal

**Proyecto propio para descargar videos desde la plataforma de Cámaras de Personal.**

Este programa toma como input el periodo de tiempo que uno quiere que inicie la descarga, con inicio y fin. Luego requiere el **SessionToken** de su cuenta, el cual puede verse con F12, network e inspeccionando cualquier request. Finalmente pide que cámara quiere uno descargar los videos.

Actualmente funciona solo para cámaras personales mías, pero la idea es que en un futuro cercano se automatice y pueda usarlo cualquier persona desde cualquier configuración y cámaras.

El mismo fue desarrollado enteramente por mi, usando Gemini solo como consulta, averiguando conceptos, implementaciones y código por mi cuenta. Fue un proyecto bastante divertido, ya que debí aprender más en profundidad acerca de las **HTTP Request**, así como sus headers y la importancia de los **Session Tokens**.

Algunos errores comunes que tuve fueron el descubrir como evitar el error 403, ya que si intentaba descargar demasiados videos al mismo, i.e. enviar demasiadas request al servidor, el mismo me devovlía HTTP 403 como respuesta. Incluso esto me llevó a tener mi IP restringida de sitios como TikTok los cuales usan el mismo servidor Amazon AWS que el de las cámaras de Personal.

---

## To-Do List

* Modificar dinámicamente los headers del POST en request.py para que el programa no funcione para una configuración específica. Ejemplo: Tengo Hardcodeado el header "sec-ch-ua-platform" como si fuese "Windows", pero debo poder hacer que un usuario de MAC que quiera usar el programa no deba cambiar manualmente este campo, sino que el programa mismo lo hace.
* Añadir los casos de los diferentes códigos HTTP en el GET de request.py
* Que el programa pueda pausarse. Es decir, que el programa detecte cuando se venció el SessionToken, detenga la ejecución y promptee un input para que el usuario ponga el nuevo SessionToken.
* Si un clip da error, el programa espera 5 segundos, vuelve a intentar ese clip, y repite hasta 3 veces. Si sigue fallando, lo saltea.
* Las cámaras y sus ID que tengo hardcodeadas en request.py debería cambiarlas para que uno pueda ponerlas y no estén las mías. Además podría automatizar el proceso de conseguir dichas ID.
* Entre menos input deba poner el usuario mejor.