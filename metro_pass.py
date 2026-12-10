import unittest
from metro import TarjetaTransporte , TarjetaEstandar , MontoInvalidoError , SaldoInsuficienteError , TarjetaEstudiante , TarjetaPostpago , SistemaMetro



class TestMetroPass(unittest.TestCase):

    # --- Pruebas de Abstracción, Excepciones y Lógica Base ---
    def test_01_tarjeta_base_es_abstracta(self):
        # TarjetaTransporte debe ser una clase abstracta, no se puede instanciar
        with self.assertRaises(TypeError):
            _ = TarjetaTransporte("T-000", "Fantasma", 1000.0)

    def test_02_creacion_tarjeta_estandar(self):
        tarjeta = TarjetaEstandar("T-100", "Elena Rojas", 5000.0)
        self.assertEqual(tarjeta.obtener_saldo(), 5000.0)
        self.assertEqual(tarjeta.usuario, "Elena Rojas")

    def test_03_encapsulamiento_estricto_del_saldo(self):
        tarjeta = TarjetaEstandar("T-101", "Pedro Navas", 3000.0)
        with self.assertRaises(AttributeError):
            _ = tarjeta.__saldo
        with self.assertRaises(AttributeError):
            _ = tarjeta.saldo

    def test_04_bloqueo_recargas_invalidas_excepcion_personalizada(self):
        tarjeta = TarjetaEstandar("T-103", "Luis Fonsi", 5000.0)
        with self.assertRaises(MontoInvalidoError):
            tarjeta.recargar(-500.0)
        with self.assertRaises(MontoInvalidoError):
            tarjeta.recargar(0.0)

    def test_05_recarga_de_saldo_valida(self):
        tarjeta = TarjetaEstandar("T-102", "Ana Lopez", 1000.0)
        tarjeta.recargar(2000.0)
        self.assertEqual(tarjeta.obtener_saldo(), 3000.0)

    def test_06_pago_rechazado_excepcion_personalizada(self):
        tarjeta = TarjetaEstandar("T-105", "Juan Perez", 2000.0)
        with self.assertRaises(SaldoInsuficienteError):
            tarjeta.pagar_pasaje(3000.0)

    def test_07_pago_de_pasaje_exitoso_estandar(self):
        tarjeta = TarjetaEstandar("T-104", "Maria Paz", 5000.0)
        tarjeta.pagar_pasaje(3000.0)
        self.assertEqual(tarjeta.obtener_saldo(), 2000.0)

    # --- Pruebas de Herencia y Lógica Específica (Estudiantes) ---

    def test_08_jerarquia_clase_estudiante(self):
        tarjeta_est = TarjetaEstudiante("T-200", "Mateo Silva", 2000.0, "U. Nacional")
        self.assertTrue(issubclass(TarjetaEstudiante, TarjetaTransporte))
        self.assertEqual(tarjeta_est.institucion, "U. Nacional")

    def test_09_cobro_con_descuento_estudiantil(self):
        tarjeta_est = TarjetaEstudiante("T-201", "Sara Gomez", 2000.0, "SENA")
        # Tarifa normal de 3000. El estudiante debe pagar solo la mitad (1500).
        tarjeta_est.pagar_pasaje(3000.0)
        self.assertEqual(tarjeta_est.obtener_saldo(), 500.0)

    def test_10_estudiante_rechazado_sin_fondos_para_tarifa_con_descuento(self):
        tarjeta_est = TarjetaEstudiante("T-202", "Camilo Cruz", 1000.0, "U. de Antioquia")
        # Tarifa normal de 3000, con descuento es 1500. Solo tiene 1000, lanza error personalizado.
        with self.assertRaises(SaldoInsuficienteError):
            tarjeta_est.pagar_pasaje(3000.0)

    # --- Pruebas de Polimorfismo y Lógica Específica (Postpago) ---

    def test_11_jerarquia_clase_postpago(self):
        self.assertTrue(issubclass(TarjetaPostpago, TarjetaTransporte))

    def test_12_viaje_permitido_generando_deuda(self):
        # Tarjeta con 1000 de saldo y un límite de deuda aprobado de 10000
        tarjeta_post = TarjetaPostpago("T-300", "Diana Torres", 1000.0, 10000.0)
        tarjeta_post.pagar_pasaje(3000.0)
        # 1000 - 3000 = -2000. Es un valor negativo permitido por el cupo.
        self.assertEqual(tarjeta_post.obtener_saldo(), -2000.0)

    def test_13_viaje_rechazado_por_exceder_limite_de_deuda(self):
        # Tarjeta con 1000 de saldo y un límite de deuda de 2000
        tarjeta_post = TarjetaPostpago("T-301", "Jorge Rico", 1000.0, 2000.0)
        # Trata de pagar tarifa de 5000. Saldo quedaría en -4000. Supera el límite de -2000.
        with self.assertRaises(SaldoInsuficienteError):
            tarjeta_post.pagar_pasaje(5000.0)

    # --- Pruebas de Composición y Orquestación Central ---

    def test_14_sistema_registra_y_busca_tarjetas(self):
        sistema = SistemaMetro()
        tarjeta = TarjetaEstandar("T-999", "Bruce Wayne", 50000.0)
        sistema.registrar_tarjeta(tarjeta)
        
        resultado = sistema.buscar_tarjeta("T-999")
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado.usuario, "Bruce Wayne")

    def test_15_sistema_calcula_saldo_total_recaudado(self):
        sistema = SistemaMetro()
        sistema.registrar_tarjeta(TarjetaEstandar("T-001", "Usuario 1", 5000.0))
        sistema.registrar_tarjeta(TarjetaEstudiante("T-002", "Usuario 2", 2000.0, "U"))
        sistema.registrar_tarjeta(TarjetaPostpago("T-003", "Usuario 3", -1000.0, 5000.0))
        
        # Total en el sistema = 5000 + 2000 - 1000 = 6000.0
        self.assertEqual(sistema.calcular_saldo_total(), 6000.0)


if __name__ == '__main__':
    unittest.main()