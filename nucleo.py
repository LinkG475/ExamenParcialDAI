from dataclasses import dataclass

@dataclass
class Bibliotecario:
    def __init__(self, nombre_empleado, codigo_usuario):
        self.nombre_empleado = nombre_empleado
        nombre_empleado : str
        self.codigo_usuario = codigo_usuario
        codigo_usuario : str        
        
@dataclass
class Recurso:
    def __init__(self, sku):
        self.sku = sku
        sku : str
        self.tiempo_retraso = 2
        self.tiempo_retraso : int
    def calcular_multa(self):
        multa = self.tiempo_retraso * 2
        return multa
    def asignar_tiempo_retraso(self, tiempo):
        if(tiempo.type() == int):
            self.tiempo_retraso = tiempo

@dataclass
class PrestamoLibro(Recurso):
    def __init__(self, sku):
        super().__init__(sku)
    def calcular_multa(self):
        multa = 2.5 *  self.tiempo_retraso
        return multa
    
@dataclass
class UsoSalaEstudio(Recurso):
    def __init__(self, sku:str):
        super().__init__(sku)
        self.factor = 1
    def calcular_multa(self):
        multa = self.factor *  self.tiempo_retraso
        return multa
    def modificar_factor(self, en_espera):
        if(en_espera > 1 and en_espera.type() == int):
            self.factor = en_espera


@dataclass
class RegistroAtencion:
    def __init__(self, sku, nombre_empleado, codigo_usuario, carnet):
        Bibliotecario.__init__(nombre_empleado, codigo_usuario)
        self.sku = sku
        self.carnet = carnet
        carnet : str 
        self.__recursos = []
    def cargar_recurso(self, Recurso:Recurso):
        if self.__recursos == 4:
            ValueError("Limite de recursos por sesion alcanzado")
        self.__recursos.append(Recurso)

    def calcular_multas(self):
        for recurso in self.__recursos:
            multaTotal += recurso.calcular_multa()
        return multaTotal
    
