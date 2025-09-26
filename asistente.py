import pyttsx3
import speech_recognition as sr
import pywhatkit
import webbrowser
import datetime
import time
import threading

#voz en español mexico
id_voz_espanol = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_SABINA_11.0"

# variable para controlar recordatorios
recordatorios_activados = False


def escuchar_microfono():
    """Convierte audio del microfono a texto"""
    r = sr.Recognizer()

    with sr.Microphone() as microfono:
        r.pause_threshold = 0.8
        print("Escuchando... habla ahora")

        try:
            r.adjust_for_ambient_noise(microfono, duration=0.5)
            audio = r.listen(microfono, timeout=5, phrase_time_limit=10)
            print("Procesando...")

            comando = r.recognize_google(audio, language="es-es")
            print(f"Dijiste: {comando}")
            return comando.lower()

        except sr.WaitTimeoutError:
            print("No escuche nada")
            return "esperando"
        except sr.UnknownValueError:
            print("No entendi, intenta de nuevo")
            return "esperando"
        except Exception as e:
            print(f"Error: {e}")
            return "esperando"


def obtener_comando():
    """El usuario puede elegir voz o texto"""
    print("\n1. Presiona ENTER para usar voz")
    print("2. Escribe 'texto' para escribir")

    opcion = input("Tu eleccion: ").strip().lower()

    if opcion == "texto":
        comando = input("Escribe tu comando: ")
        print(f"Escribiste: {comando}")
        return comando.lower()
    else:
        return escuchar_microfono()


def hablar(mensaje):
    """El asistente habla"""
    try:
        engine = pyttsx3.init()
        engine.setProperty("voice", id_voz_espanol)
        engine.say(mensaje)
        engine.runAndWait()
        print(f"Asistente: {mensaje}")
    except:
        print(f"Asistente: {mensaje}")


def ejercicio_respiracion():
    """Ejercicio basico de respiracion 4-4-4"""
    hablar("Vamos a respirar juntos para relajarnos")
    hablar("Ponte comodo y cierra los ojos si quieres")

    time.sleep(3)
    hablar("Haremos 3 respiraciones profundas")

    for i in range(1, 4):
        hablar(f"Respiracion {i}")
        time.sleep(1)

        hablar("Inhala por la nariz")
        print("Inhalando... 4 segundos")
        time.sleep(4)

        hablar("Manten el aire")
        print("Manteniendo... 4 segundos")
        time.sleep(4)

        hablar("Exhala por la boca")
        print("Exhalando... 4 segundos")
        time.sleep(4)

        if i < 3:
            time.sleep(2)

    hablar("Muy bien. Ejercicio completado")


def ejercicio_meditacion():
    """Meditacion guiada simple de 2 minutos"""
    hablar("Vamos a meditar juntos por 2 minutos")
    hablar("Sientate comodo y cierra los ojos")

    time.sleep(3)

    hablar("Enfocate en tu respiracion natural")
    time.sleep(10)

    hablar("Si tu mente se distrae, vuelve a la respiracion")
    time.sleep(15)

    hablar("Siente donde estas sentado")
    time.sleep(10)

    hablar("Continuemos en silencio")
    time.sleep(30)

    hablar("Mueve suavemente tus dedos")
    time.sleep(3)

    hablar("Abre los ojos cuando estes listo")
    time.sleep(2)

    hablar("Meditacion completada")


def musica_relajante():
    """Reproduce musica relajante de YouTube"""
    tipos_musica = [
        "musica relajante para dormir",
        "sonidos de lluvia para relajarse",
        "musica zen meditacion",
        "sonidos de la naturaleza",
        "musica instrumental relajante",
        "musica para reducir ansiedad"
    ]

    hablar("Que tipo de musica relajante prefieres?")
    print("\nOpciones disponibles:")
    for i, musica in enumerate(tipos_musica, 1):
        print(f"{i}. {musica}")

    try:
        seleccion = input("\nElige un numero (1-6) o presiona ENTER para aleatorio: ").strip()

        if seleccion and seleccion.isdigit() and 1 <= int(seleccion) <= 6:
            musica_elegida = tipos_musica[int(seleccion) - 1]
        else:
            import random
            musica_elegida = random.choice(tipos_musica)

        hablar(f"Reproduciendo {musica_elegida}")
        pywhatkit.playonyt(musica_elegida)

    except Exception as e:
        hablar("Error al reproducir musica. Abriendo YouTube")
        webbrowser.open("https://www.youtube.com/results?search_query=musica+relajante")


def buscar_tecnicas_relajacion():
    """Busca tecnicas de relajacion en Google"""
    hablar("Que tecnica de relajacion quieres buscar?")

    tecnicas_comunes = [
        "tecnicas de respiracion para ansiedad",
        "ejercicios de relajacion muscular",
        "meditacion para principiantes",
        "yoga relajante",
        "tecnicas de mindfulness",
        "como reducir el estres"
    ]

    print("\nTecnicas populares:")
    for i, tecnica in enumerate(tecnicas_comunes, 1):
        print(f"{i}. {tecnica}")

    try:
        opcion = input("\nElige un numero (1-6) o describe tu propia busqueda: ").strip()

        if opcion.isdigit() and 1 <= int(opcion) <= 6:
            busqueda = tecnicas_comunes[int(opcion) - 1]
        elif opcion:
            busqueda = f"tecnicas de relajacion {opcion}"
        else:
            busqueda = "tecnicas de relajacion y bienestar mental"

        hablar(f"Buscando informacion sobre {busqueda}")
        url_google = f"https://www.google.com/search?q={busqueda.replace(' ', '+')}"
        webbrowser.open(url_google)

    except Exception as e:
        hablar("Error en la busqueda. Abriendo Google")
        webbrowser.open("https://www.google.com")


def sistema_recordatorios_google():
    """Crea recordatorios usando Google Calendar via web"""
    hablar("Te ayudo a crear recordatorios de autocuidado")

    # opciones de recordatorios
    tipos_recordatorio = [
        "Ejercicio de respiracion (cada 2 horas)",
        "Tomar agua (cada hora)",
        "Descanso y estiramiento (cada 3 horas)",
        "Chequeo emocional (2 veces al dia)",
        "Meditacion (todos los dias)"
    ]

    print("\nTipos de recordatorios disponibles:")
    for i, recordatorio in enumerate(tipos_recordatorio, 1):
        print(f"{i}. {recordatorio}")

    try:
        opcion = input("\nElige que recordatorio crear (1-5): ").strip()

        if opcion.isdigit() and 1 <= int(opcion) <= 5:
            recordatorio_elegido = tipos_recordatorio[int(opcion) - 1]

            hablar(f"Creando recordatorio: {recordatorio_elegido}")
            hablar("Abriendo Google Calendar para que configures el recordatorio")

            # abre Google Calendar con evento pre-llenado
            titulo = recordatorio_elegido.split(" - ")[0]
            url_calendar = f"https://calendar.google.com/calendar/render?action=TEMPLATE&text={titulo.replace(' ', '%20')}&details=Recordatorio%20de%20autocuidado"
            webbrowser.open(url_calendar)

        else:
            hablar("Opcion no valida")

    except Exception as e:
        hablar("Error al crear recordatorio. Abriendo Google Calendar")
        webbrowser.open("https://calendar.google.com")


def mostrar_menu():
    """Muestra el menu de comandos disponibles"""
    hablar("Hola Juan, soy tu asistente de bienestar mental")
    print("\nCOMANDOS DISPONIBLES:")
    print("- 'respiracion' - Ejercicio de respiracion")
    print("- 'meditacion' - Meditacion guiada")
    print("- 'musica' - Musica relajante de YouTube")
    print("- 'tecnicas' - Buscar tecnicas de relajacion en Google")
    print("- 'recordatorio calendar' - Crear recordatorios en Google Calendar")
    print("- 'adios' - Terminar programa")
    print("-" * 50)


def main():
    """Funcion principal del asistente"""
    print("ASISTENTE DE BIENESTAR MENTAL")
    print("Verificando microfono...")

    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=1)
        print("Microfono funcionando")
    except Exception as e:
        print(f"Problema con microfono: {e}")
        print("Puedes usar modo texto escribiendo 'texto'")

    mostrar_menu()

    # bucle principal
    while True:
        comando = obtener_comando()
        print(f"Comando: {comando}")

        # Comandos de bienestar mental
        if "respiracion" in comando or "respiración" in comando or "respirar" in comando:
            ejercicio_respiracion()

        elif "meditacion" in comando or "meditación" in comando or "meditar" in comando:
            ejercicio_meditacion()

        elif "musica" in comando or "música" in comando:
            musica_relajante()

        elif "tecnicas" in comando or "técnicas" in comando:
            buscar_tecnicas_relajacion()

        elif "recordatorio calendar" in comando or "google calendar" in comando or "recordatorio" in comando:
            sistema_recordatorios_google()

        elif "adios" in comando or "adiós" in comando or "salir" in comando:
            hablar("Hasta luego Juan. Cuida tu bienestar mental")
            break

        elif "esperando" not in comando:
            hablar("No entendi ese comando. Intenta con: respiracion, meditacion, musica, tecnicas, o adios")


if __name__ == "__main__":
    # verificar que las librerias esten instaladas
    try:
        import speech_recognition as sr

        print("speech_recognition disponible")
    except ImportError:
        print("Instala con: pip install SpeechRecognition")
        exit()

    try:
        import pywhatkit

        print("pywhatkit disponible")
    except ImportError:
        print("Instala con: pip install pywhatkit")
        exit()

    main()