class procesar_texto:

    def validar_texto(self, texto):
        """
        Valida que el texto cumpla con los requisitos básicos
        """
        if texto is None:
            return False, "El texto no puede ser None"
        
        if not isinstance(texto, str):
            return False, "El texto debe ser una cadena de caracteres"    

        if len(texto.strip()) == 0:
            return False, "El texto no puede estar vacío"   

        return True, "Texto válido"
    
