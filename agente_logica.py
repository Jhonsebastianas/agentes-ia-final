# -*- coding: utf-8 -*-

class AgenteReactivoSimple:
    """
    Agente que reacciona inmediatamente a una percepción con una acción predefinida.
    Basado en reglas simples de hábitos saludables.
    """
    def __init__(self):
        self.reglas = {
            "tengo sueño": "Toma una siesta de 20 minutos o duerme 8 horas hoy.",
            "tengo hambre": "Come una fruta o un snack saludable (nueces, yogur).",
            "tengo sed": "Bebe un vaso de agua inmediatamente.",
            "estoy estresado": "Realiza 5 minutos de respiración profunda o camina un poco.",
            "me duele la espalda": "Levántate y estira los brazos y la espalda.",
            "estoy aburrido": "Lee un libro o aprende algo nuevo por 15 minutos.",
            "quiero comer dulce": "Prueba con una fruta dulce como mango o banano.",
            "no quiero hacer ejercicio": "Solo haz 5 minutos, ¡es mejor que nada!",
        }

    def actuar(self, percepcion):
        """
        Recibe una percepción (texto) y devuelve una acción (consejo).
        """
        percepcion = percepcion.lower().strip()
        # Búsqueda simple
        if percepcion in self.reglas:
            return self.reglas[percepcion]
        
        # Búsqueda aproximada (si la percepción contiene palabras clave)
        for clave, accion in self.reglas.items():
            if clave in percepcion:
                return accion
                
        return "No tengo un consejo específico para eso, pero recuerda: ¡la salud es lo primero!"


class AgenteConMemoria:
    """
    Agente que basa sus decisiones en el historial de percepciones (memoria).
    Detecta patrones para dar consejos más complejos.
    """
    def __init__(self):
        self.memoria = []
        # Reglas basadas en secuencias o acumulaciones
        self.reglas_complejas = {
            "comida_chatarra_3": "¡Cuidado! Has comido comida chatarra 3 veces seguidas. Tu cuerpo necesita nutrientes.",
            "agua_baja": "Has reportado poca agua recientemente. ¡Hidrátate ahora mismo!",
            "sedentarismo": "Llevas mucho tiempo sin actividad física registrada. ¡Muévete!",
            "buen_camino": "¡Excelente racha! Sigue manteniendo esos buenos hábitos."
        }

    def percibir(self, percepcion):
        """
        Agrega una nueva percepción a la memoria.
        """
        if percepcion:
            self.memoria.append(percepcion.lower().strip())

    def actuar(self):
        """
        Analiza la memoria y devuelve una acción basada en el historial.
        """
        if not self.memoria:
            return "Aún no tengo suficiente información. ¡Cuéntame qué has hecho hoy!"

        # Análisis de patrones
        conteo_chatarra = sum(1 for p in self.memoria[-5:] if p in ["hamburguesa", "pizza", "dulces", "gaseosa", "fritos"])
        conteo_agua = sum(1 for p in self.memoria[-5:] if "agua" in p)
        conteo_ejercicio = sum(1 for p in self.memoria[-5:] if p in ["correr", "gimnasio", "caminar", "deporte"])
        conteo_saludable = sum(1 for p in self.memoria[-5:] if p in ["ensalada", "fruta", "agua", "verduras"])

        if conteo_chatarra >= 3:
            return self.reglas_complejas["comida_chatarra_3"]
        
        if len(self.memoria) >= 3 and conteo_agua == 0:
            return self.reglas_complejas["agua_baja"]
            
        if len(self.memoria) >= 5 and conteo_ejercicio == 0:
            return self.reglas_complejas["sedentarismo"]
            
        if conteo_saludable >= 3:
            return self.reglas_complejas["buen_camino"]

        return f"Registrado: {self.memoria[-1]}. Sigue tomando buenas decisiones."

    def reiniciar_memoria(self):
        self.memoria = []
        return "Memoria reiniciada."
