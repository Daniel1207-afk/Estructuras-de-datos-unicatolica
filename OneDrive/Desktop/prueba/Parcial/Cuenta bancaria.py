class CuentaBancaria:
    def __init__(self, nombre_titular, numero_cuenta, tipo_cuenta, saldo=0):
        self.nombre_titular = nombre_titular
        self.numero_cuenta = numero_cuenta
        self.tipo_cuenta = tipo_cuenta
        self.__saldo = saldo

    # Getter para el saldo (solo lectura)
    @property
    def saldo(self):
        return self.__saldo

    # Método para mostrar información de la cuenta
    def informacion_cuenta(self):
        return {
            "Nombre del titular": self.nombre_titular,
            "Número de cuenta": self.numero_cuenta,
            "Tipo de cuenta": self.tipo_cuenta,
            "Saldo": self.__saldo
        }

    # Método para consultar el saldo
    def consultar_saldo(self):
        return f"El saldo actual es: {self.__saldo}"

    # Método para consignar dinero
    def consignar(self, monto):
        if monto > 0:
            self.__saldo += monto
            return f"Consignación exitosa. Nuevo saldo: {self.__saldo}"
        else:
            return "El monto debe ser positivo."

    # Método para retirar dinero
    def retirar(self, monto):
        if monto > 0:
            if monto <= self.__saldo:
                self.__saldo -= monto
                return f"Retiro exitoso. Nuevo saldo: {self.__saldo}"
            else:
                return "Saldo insuficiente para realizar el retiro."
        else:
            return "El monto debe ser positivo."
        



