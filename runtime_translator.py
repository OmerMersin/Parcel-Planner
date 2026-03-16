import os

from PyQt6.QtCore import QTranslator


ES_TRANSLATIONS = {
    "A Coordinates: ({0}, {1})": "Coordenadas A: ({0}, {1})",
    "A plot clicked": "Se hizo clic en una parcela",
    "Acceleration Buffer (meters)": "Margen de aceleracion (metros)",
    "Adjusted: {0:.2f} m x {1:.2f} m": "Ajustado: {0:.2f} m x {1:.2f} m",
    "Advanced": "Avanzado",
    "Altitude (meters)": "Altitud (metros)",
    "Altitude: {0}": "Altitud: {0}",
    "Another plot in the same column has the same color.\n": "Otra parcela en la misma columna tiene el mismo color.\n",
    "Application Dose (liters/hectare)": "Dosis de aplicacion (litros/hectarea)",
    "Application Dose: {0}": "Dosis de aplicacion: {0}",
    "Apply": "Aplicar",
    "Area is too small for this layout. Disable fit area or make the plot larger.": "El area es demasiado pequena para este diseno. Desactive ajustar al area o aumente el tamano de la parcela.",
    "B Coordinates: ({0}, {1})": "Coordenadas B: ({0}, {1})",
    "Blue": "Azul",
    "C Coordinates: ({0}, {1})": "Coordenadas C: ({0}, {1})",
    "Calculated Ground Speed: 0 km/h - 0 m/s": "Velocidad de avance calculada: 0 km/h - 0 m/s",
    "Calculated Ground Speed: N/A": "Velocidad de avance calculada: N/D",
    "Calculated Ground Speed: {0:.2f} km/h - {1:.2f} m/s": "Velocidad de avance calculada: {0:.2f} km/h - {1:.2f} m/s",
    "Cancel": "Cancelar",
    "Change Language": "Cambiar idioma",
    "Channel Number": "Numero de canal",
    "Click to pick {0} on the map": "Haga clic para seleccionar {0} en el mapa",
    "Clear Plots": "Limpiar parcelas",
    "Color '{0}' is used {1} times, which exceeds the number of columns ({2}).\n": "El color '{0}' se usa {1} veces, lo que supera el numero de columnas ({2}).\n",
    "Color Usage Limit Reached": "Limite de uso de color alcanzado",
    "Color: {0}": "Color: {0}",
    "Confirmation": "Confirmacion",
    "Confirm Quit": "Confirmar salida",
    "Continue Next Page": "Continuar",
    "Coordinate A": "Coordenada A",
    "Coordinate B": "Coordenada B",
    "Coordinate C": "Coordenada C",
    "Coordinate D": "Coordenada D",
    "Coordinates:": "Coordenadas:",
    "Count X: {0}": "Cantidad X: {0}",
    "Count Y: {0}": "Cantidad Y: {0}",
    "Cyan": "Cian",
    "D Coordinates: ({0}, {1})": "Coordenadas D: ({0}, {1})",
    "Dark blue": "Azul oscuro",
    "Dark green": "Verde oscuro",
    "Dark red": "Rojo oscuro",
    "Dark yellow": "Amarillo oscuro",
    "Data Mismatch": "Incompatibilidad de datos",
    "Designed: {0:.2f} m x {1:.2f} m": "Disenado: {0:.2f} m x {1:.2f} m",
    "Do you want plots to fit the area?": "Desea ajustar las parcelas al area?",
    "Do you want to proceed anyway?": "Desea continuar de todos modos?",
    "Do you want to quit without saving?": "Desea salir sin guardar?",
    "Duplicate Color": "Color duplicado",
    "English": "Ingles",
    "End: Lat: {0}, Lon: {1}": "Fin: Lat: {0}, Lon: {1}",
    "Failed to open planner state: {0}": "No se pudo abrir el estado del planificador: {0}",
    "Failed to restore planner state: {0}": "No se pudo restaurar el estado del planificador: {0}",
    "Failed to save planner state: {0}": "No se pudo guardar el estado del planificador: {0}",
    "File": "Archivo",
    "First Choose a Color": "Primero elija un color",
    "First Save the Area Coordinates": "Primero guarde las coordenadas del area",
    "Fit area: {0}": "Ajustar al area: {0}",
    "Fit Failed": "Ajuste fallido",
    "Fit Warning": "Advertencia de ajuste",
    "Gap X:": "Separacion X:",
    "Gap X: {0:.2f} meters": "Separacion X: {0:.2f} metros",
    "Gap X: {0} meters": "Separacion X: {0} metros",
    "Gap Y:": "Separacion Y:",
    "Gap Y: {0:.2f} meters": "Separacion Y: {0:.2f} metros",
    "Gap Y: {0} meters": "Separacion Y: {0} metros",
    "General Layout Information:": "Informacion general del diseno:",
    "Generate Mission for {0}": "Generar mision para {0}",
    "Generated Paths by Color:": "Trayectorias generadas por color:",
    "Generate Report": "Generar informe",
    "Gray": "Gris",
    "Green": "Verde",
    "Grid Check": "Revision de cuadricula",
    "Information": "Informacion",
    "Invalid Altitude": "Altitud no valida",
    "Invalid Input": "Entrada no valida",
    "Invalid input for application dose: {0}": "Entrada no valida para la dosis de aplicacion: {0}",
    "Invalid input for nozzle number: {0}": "Entrada no valida para el numero de boquillas: {0}",
    "Invalid input for nozzle rate: {0}": "Entrada no valida para el caudal de boquilla: {0}",
    "Invalid input for spraying width: {0}": "Entrada no valida para el ancho de aplicacion: {0}",
    "Invalid lat - lon": "Latitud/longitud no validas",
    "Lat: {0}, Lon: {1}": "Lat: {0}, Lon: {1}",
    "Liquid Name: {0}": "Nombre de tratamiento: {0}",
    "MAVLink script generated and saved at '{0}'": "Script MAVLink generado y guardado en '{0}'",
    "Magenta": "Magenta",
    "meters": "metros",
    "Mission cannot be created": "No se puede crear la mision",
    "Mission created successfully": "Mision creada correctamente",
    "Night Mode": "Modo nocturno",
    "No Color Selected": "No hay color seleccionado",
    "No non-white treatments in current design.": "No hay tratamientos no blancos en el diseno actual.",
    "No path generated.": "No se genero ninguna trayectoria.",
    "No Plot Points": "No hay puntos de parcela",
    "No Plots": "No hay parcelas",
    "No plot points found for the current color.": "No se encontraron puntos de parcela para el color actual.",
    "Nozzle flow rate (liters/minute)": "Caudal de boquilla (litros/minuto)",
    "Nozzle Number: {0}": "Numero de boquillas: {0}",
    "Nozzle Rate: {0}": "Caudal de boquilla: {0}",
    "Number of Nozzles": "Numero de boquillas",
    "None": "Ninguno",
    "Open": "Abrir",
    "Open a file": "Abrir archivo",
    "Open Failed": "Apertura fallida",
    "Open Planner State": "Abrir estado del planificador",
    "Open Text File": "Abrir archivo de texto",
    "Parameters:": "Parametros:",
    "Parameters: Not available": "Parametros: No disponibles",
    "Path Coordinates:": "Coordenadas de trayectoria:",
    "Path coordinates do not match parcel points.": "Las coordenadas de la trayectoria no coinciden con los puntos de parcela.",
    "Planning Window": "Ventana de planificacion",
    "Planning Window Error": "Error de ventana de planificacion",
    "Please calculate the velocity before generating the mission.": "Calcule la velocidad antes de generar la mision.",
    "Please check inputs for coordinates": "Revise las entradas de coordenadas",
    "Please check the input fields and try again.": "Revise los campos de entrada e intente de nuevo.",
    "Please enter a valid altitude.": "Introduzca una altitud valida.",
    "Please enter a valid application dose.": "Introduzca una dosis de aplicacion valida.",
    "Please enter a valid nozzle number.": "Introduzca un numero de boquillas valido.",
    "Please enter a valid nozzle rate.": "Introduzca un caudal de boquilla valido.",
    "Please enter a valid spraying width.": "Introduzca un ancho de aplicacion valido.",
    "Please save the area and generate plots first.": "Primero guarde el area y genere las parcelas.",
    "Please select a color to calculate velocity.": "Seleccione un color para calcular la velocidad.",
    "Plot {0}:": "Parcela {0}:",
    "Plot Height:": "Altura de parcela:",
    "Plot Height: {0:.2f} meters": "Altura de parcela: {0:.2f} metros",
    "Plot Height: {0:.2f} meters (~ {1})": "Altura de parcela: {0:.2f} metros (~ {1})",
    "Plot Height: {0} meters": "Altura de parcela: {0} metros",
    "Plot Layout Report": "Informe de diseno de parcelas",
    "Plot Planner": "Planificador de parcelas",
    "Plot size is smaller than designed.\nDesigned: {0:.2f} m x {1:.2f} m\nAdjusted: {2:.2f} m x {3:.2f} m\nYou can disable fit to keep designed plot size.\nConfirm to continue?": "El tamano de la parcela es menor que el diseno.\nDisenado: {0:.2f} m x {1:.2f} m\nAjustado: {2:.2f} m x {3:.2f} m\nPuede desactivar el ajuste para mantener el tamano disenado.\nConfirma continuar?",
    "Plot size preserved: {0}": "Tamano de parcela conservado: {0}",
    "Plot Structure and Colors:": "Estructura de parcelas y colores:",
    "Plot Width:": "Ancho de parcela:",
    "Plot Width: {0:.2f} meters": "Ancho de parcela: {0:.2f} metros",
    "Plot Width: {0:.2f} meters (~ {1})": "Ancho de parcela: {0:.2f} metros (~ {1})",
    "Plot Width: {0} meters": "Ancho de parcela: {0} metros",
    "Plots on X axis:": "Parcelas en el eje X:",
    "Plots on Y axis:": "Parcelas en el eje Y:",
    "Point: Lat: {0}, Lon: {1}": "Punto: Lat: {0}, Lon: {1}",
    "Preserve plot size?": "Conservar tamano de parcela?",
    "Previous Window": "Ventana anterior",
    "Process": "Procesar",
    "Quit without Saving": "Salir sin guardar",
    "Red": "Rojo",
    "Report created successfully": "Informe creado correctamente",
    "Report generated and saved at '{0}'": "Informe generado y guardado en '{0}'",
    "Restore Failed": "Restauracion fallida",
    "Restore Successful": "Restauracion completada",
    "Planner state has been restored successfully.": "El estado del planificador se ha restaurado correctamente.",
    "Rows {0} have empty (white) plots.\n": "Las filas {0} tienen parcelas vacias (blancas).\n",
    "Save": "Guardar",
    "Save and Quit": "Guardar y salir",
    "Save Failed": "Guardado fallido",
    "Save File": "Guardar archivo",
    "Save Mission": "Guardar mision",
    "Save Planner State": "Guardar estado del planificador",
    "Save Successful": "Guardado completado",
    "App state has been saved successfully.": "El estado de la aplicacion se ha guardado correctamente.",
    "Planner state has been saved successfully.": "El estado del planificador se ha guardado correctamente.",
    "Save the mission": "Guardar mision",
    "Save your work": "Guardar su trabajo",
    "Saving Failed!": "Guardado fallido",
    "Segment {0}:": "Segmento {0}:",
    "Settings": "Configuracion",
    "Spanish": "Espanol",
    "Speed Not Calculated": "Velocidad no calculada",
    "Spray Off": "Pulverizacion apagada",
    "Spray On": "Pulverizacion encendida",
    "Spraying Width": "Ancho de aplicacion",
    "Spraying Width: {0}": "Ancho de aplicacion: {0}",
    "Spraying Width Error": "Error de ancho de aplicacion",
    "Start: Lat: {0}, Lon: {1}": "Inicio: Lat: {0}, Lon: {1}",
    "The color '{0}' has been used {1} times, which is as much as the column number ({2}).\nDo you want to exceed this limit?": "El color '{0}' se ha usado {1} veces, igual que el numero de columnas ({2}).\nDesea superar este limite?",
    "The plot height cannot be evenly divided by the spraying width.": "La altura de la parcela no puede dividirse de forma exacta por el ancho de aplicacion.",
    "There are no plots available for calculation.": "No hay parcelas disponibles para el calculo.",
    "There are no plots to generate a report.": "No hay parcelas para generar un informe.",
    "There are no plots with the selected color.": "No hay parcelas con el color seleccionado.",
    "To generate a path you should choose a color first.": "Para generar una trayectoria debe elegir primero un color.",
    "To generate a path you should save the coordinates first.": "Para generar una trayectoria debe guardar primero las coordenadas.",
    "To generate the mission successfully firstly pick the color for the mission": "Para generar la mision correctamente, primero seleccione el color de la mision.",
    "To generate the mission successfully pick the color for the mission": "Para generar la mision correctamente, seleccione el color de la mision.",
    "To generate the mission successfully save the map location and generate the path.": "Para generar la mision correctamente, guarde la ubicacion del mapa y genere la trayectoria.",
    "Total Height: {0:.2f} meters": "Altura total: {0:.2f} metros",
    "Total Height: {0} meters": "Altura total: {0} metros",
    "Total Path Length: 0 meters": "Longitud total de trayectoria: 0 metros",
    "Total Path Length: {0:.2f} km": "Longitud total de trayectoria: {0:.2f} km",
    "Total Path Length: {0:.2f} meters": "Longitud total de trayectoria: {0:.2f} metros",
    "Total Width: {0:.2f} meters": "Ancho total: {0:.2f} metros",
    "Total Width: {0} meters": "Ancho total: {0} metros",
    "Total X: {0}m": "Total X: {0} m",
    "Total Y: {0}m": "Total Y: {0} m",
    "Treatments in Design:": "Tratamientos en el diseno:",
    "Updated on {0}": "Actualizado el {0}",
    "Warning": "Advertencia",
    "White": "Blanco",
    "white": "blanco",
    "Wrong Input": "Entrada incorrecta",
    "Yellow": "Amarillo",
    "You can disable fit to keep designed plot size.": "Puede desactivar el ajuste para mantener el tamano disenado.",
    "lat:": "lat:",
    "lon:": "lon:",
    "{0} Do you want to apply this color?": "{0} Desea aplicar este color?",
}


ES_PREFIX_TRANSLATIONS = {
    "Failed to open app state: ": "No se pudo abrir el estado de la aplicacion: ",
    "Failed to open planner state: ": "No se pudo abrir el estado del planificador: ",
    "Failed to open planning window: ": "No se pudo abrir la ventana de planificacion: ",
    "Failed to restore app state: ": "No se pudo restaurar el estado de la aplicacion: ",
    "Failed to restore planner state: ": "No se pudo restaurar el estado del planificador: ",
    "Failed to save app state: ": "No se pudo guardar el estado de la aplicacion: ",
    "Failed to save planner state: ": "No se pudo guardar el estado del planificador: ",
    "Invalid input for count X: ": "Entrada no valida para cantidad en X: ",
    "Invalid input for count Y: ": "Entrada no valida para cantidad en Y: ",
    "Invalid input for gap X: ": "Entrada no valida para separacion X: ",
    "Invalid input for gap Y: ": "Entrada no valida para separacion Y: ",
    "Invalid input for height: ": "Entrada no valida para altura: ",
    "Invalid input for width: ": "Entrada no valida para ancho: ",
    "MAVLink script generated and saved at '": "Script MAVLink generado y guardado en '",
    "Report generated and saved at '": "Informe generado y guardado en '",
}


class RuntimeTranslator(QTranslator):
    def __init__(self):
        super().__init__()
        self.language = "en"

    def set_language(self, language: str):
        self.language = (language or "en").lower()

    def translate(self, context, source_text, disambiguation=None, n=-1):
        if not self.language.startswith("es"):
            return ""
        if source_text in ES_TRANSLATIONS:
            return ES_TRANSLATIONS[source_text]
        for prefix, translated_prefix in ES_PREFIX_TRANSLATIONS.items():
            if source_text.startswith(prefix):
                return translated_prefix + source_text[len(prefix):]
        return ""


runtime_translator = RuntimeTranslator()
qt_translator = QTranslator()


def install_runtime_translator(app, language: str):
    """Install only runtime dictionary translations."""
    if app is None:
        return
    app.removeTranslator(runtime_translator)
    lang = (language or "en").lower()
    if lang.startswith("es"):
        runtime_translator.set_language(lang)
        app.installTranslator(runtime_translator)


def install_app_translators(app, language: str, qm_path: str = ""):
    """
    Install optional Qt .qm translator first, then runtime dictionary overrides.
    Runtime translations guarantee wording consistency even when .qm is incomplete.
    """
    if app is None:
        return
    app.removeTranslator(qt_translator)
    app.removeTranslator(runtime_translator)

    lang = (language or "en").lower()
    if lang.startswith("es"):
        if qm_path and os.path.exists(qm_path):
            if qt_translator.load(qm_path):
                app.installTranslator(qt_translator)

        runtime_translator.set_language(lang)
        app.installTranslator(runtime_translator)
