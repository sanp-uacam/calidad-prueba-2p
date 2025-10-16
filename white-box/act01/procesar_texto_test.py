import sys
import os

# Agregar el directorio actual al path para importar el módulo
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from procesardor_texto import procesar_texto

class TestProcesadorTextosCajaBlanca:
    
    def setup_method(self):
        """Configuración antes de cada test"""
        self.procesador = procesar_texto()
    
    # =========================================================================
    # PRUEBAS PARA validar_texto - V(G) = 4
    # =========================================================================
    
    def test_validar_texto_camino_1_none(self):
        """Camino básico 1: texto = None"""
        resultado, mensaje = self.procesador.validar_texto(None)
        assert resultado == True
        assert "None" in mensaje
    
    def test_validar_texto_camino_2_no_string(self):
        """Camino básico 2: texto no es string"""
        resultado, mensaje = self.procesador.validar_texto(123)
        assert resultado == False
        assert "cadena" in mensaje
    
    def test_validar_texto_camino_3_vacio(self):
        """Camino básico 3: texto vacío"""
        resultado, mensaje = self.procesador.validar_texto("   ")
        assert resultado == False
        assert "vacío" in mensaje
    
    def test_validar_texto_camino_4_valido(self):
        """Camino básico 4: texto válido"""
        resultado, mensaje = self.procesador.validar_texto("Hola mundo")
        assert resultado == True
        assert "válido" in mensaje
        
def ejecutar_pruebas_con_cobertura():
    """
    Ejecuta las pruebas y muestra métricas de cobertura básicas
    """
    print("EJECUTANDO PRUEBAS DE CAJA BLANCA")
    print("=" * 50)
    
    # Contadores para métricas
    total_tests = 0
    tests_exitosos = 0
    tests_fallidos = 0
    
    # Crear instancia del tester
    tester = TestProcesadorTextosCajaBlanca()
    
    # Obtener todos los métodos de prueba
    metodos_prueba = [method for method in dir(tester) 
                     if method.startswith('test_')]
    
    total_tests = len(metodos_prueba)
    
    print(f"Total de pruebas: {total_tests}")
    print("=" * 50)
    
    # Ejecutar cada prueba
    for metodo in metodos_prueba:
        try:
            tester.setup_method()
            getattr(tester, metodo)()
            print(f"✅ {metodo}: PASÓ")
            tests_exitosos += 1
        except Exception as e:
            print(f"❌ {metodo}: FALLÓ - {str(e)}")
            tests_fallidos += 1
    
    # Mostrar resumen
    print("=" * 50)
    print("RESUMEN DE PRUEBAS")
    print(f"Pruebas exitosas: {tests_exitosos}/{total_tests}")
    print(f"Pruebas fallidas: {tests_fallidos}/{total_tests}")
    print(f"Tasa de éxito: {(tests_exitosos/total_tests)*100:.1f}%")
    
    # Métricas de cobertura de caminos básicos
    print("\nOBERTURA DE CAMINOS BÁSICOS")
    metodos_complejidad = {
        'validar_texto': 4,

    }
    
    for metodo, v_g in metodos_complejidad.items():
        tests_metodo = [m for m in metodos_prueba if metodo in m]
        cobertura = len(tests_metodo) / v_g * 100
        print(f"  {metodo}: {len(tests_metodo)}/{v_g} caminos ({cobertura:.1f}%)")
    
    return tests_exitosos == total_tests

if __name__ == "__main__": 
    print()
    exito = ejecutar_pruebas_con_cobertura()
    
    if exito:
        print("\n¡TODAS LAS PRUEBAS PASARON!")
        print("La cobertura de caminos básicos es completa")
    else:
        print("\n Algunas pruebas fallaron")
        print("Revisa los casos de prueba fallidos")