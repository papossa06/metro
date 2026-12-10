from abc import abstractmethod , ABC

class MontoInvalidoError(Exception):
    pass

class SaldoInsuficienteError(Exception):
    pass

class TarjetaTransporte(ABC):
    def __init__(self , codigo , usuario , saldo):
        self.codigo = codigo
        self.usuario = usuario
        self.__saldo = saldo

    def obtener_saldo(self):
        return self.__saldo

    def modificar_saldo(self , monto):
        self.__saldo += monto

    

    @abstractmethod
    def pagar_pasaje(self , monto):
        pass

    def recargar(self , monto):
        if monto <= 0:
            raise MontoInvalidoError("No se puede recargar 0 o menor")
        self.modificar_saldo(monto)


class TarjetaEstandar(TarjetaTransporte):
    def pagar_pasaje(self , monto):
        if self.obtener_saldo() < monto:
            raise SaldoInsuficienteError("no tienes suficiente saldo")
        
        self.modificar_saldo(-monto)


class TarjetaEstudiante(TarjetaTransporte):
    def __init__(self, codigo, usuario, saldo , institucion):
        super().__init__(codigo, usuario, saldo)
        self.institucion = institucion

    def pagar_pasaje(self , monto):

        monto_descuento = monto * 0.5
        if self.obtener_saldo() < monto_descuento:
            raise SaldoInsuficienteError("no tienes suficiente saldo")

        self.modificar_saldo(-monto_descuento)

class TarjetaPostpago(TarjetaTransporte):
    def __init__(self, codigo, usuario, saldo , deuda):
        super().__init__(codigo, usuario, saldo)
        self.deuda = deuda
    
    def pagar_pasaje(self , monto):
        disponible = self.obtener_saldo() + self.deuda
        if disponible < monto:
            raise SaldoInsuficienteError("no tienes suficiente saldo")

        self.modificar_saldo(-monto)

class SistemaMetro:
    def __init__(self):
        self.tarjetas = {}

    def registrar_tarjeta(self , tarjeta):
        self.tarjetas[tarjeta.codigo] = tarjeta

    def buscar_tarjeta(self , codigo):
        return self.tarjetas.get(codigo)

    def calcular_saldo_total(self):
        acum = 0
        for tarjet in self.tarjetas.values():
            acum += tarjet.obtener_saldo()
        return acum