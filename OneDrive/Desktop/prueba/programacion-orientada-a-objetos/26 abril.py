class Pago:
    def __init__(self,cliente):
        self.cliente=cliente

    def pagar(self,*args):
        if len(args)==1:
            print(f"{self.cliente}pago a {args[0]}")
        elif len(args)==2:
            print(f"{self.cliente}pago a {args[0]}con el metodo{args[1]}")   
        else:
            print("forma de pago no soportada")

pago1=Pago("Ana")
pago1.pagar("MercadoLibre")
pago1.pagar("Amazon","Tarjeta de Credito")

          

