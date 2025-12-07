"""
Abstracción:
Se crea una clase abstracta que define un método que todas las figuras
deben implementar. OCULTA el detalle del cálculo exacto.
"""

from abc import ABC, abstractmethod

class Figura(ABC):
    # Método abstracto: obliga a las clases hijas a implementar "area"
    @abstractmethod
    def area(self):
        pass


class Rectangulo(Figura):
    # Constructor con base y altura
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    # Implementación del método abstracto
    def area(self):
        return self.base * self.altura


# Ejemplo de uso
rect = Rectangulo(4, 6)
print("Área del rectángulo:", rect.area())
"""
Encapsulación:
Se protegen los datos internos (atributo privado) y se controla el acceso
mediante métodos públicos.
"""

class Estudiante:
    def __init__(self, nombre, nota):
        # Atributo privado: no debe ser accesible directamente
        self.__nota = nota
        self.nombre = nombre

    # Método para modificar la nota controladamente
    def actualizar_nota(self, nueva_nota):
        if 0 <= nueva_nota <= 20:
            self.__nota = nueva_nota
        else:
            print("Error: nota fuera del rango permitido.")

    # Método para obtener la nota
    def obtener_nota(self):
        return self.__nota


# Ejemplo de uso
est = Estudiante("María", 18)
est.actualizar_nota(19)
print("Nota actual:", est.obtener_nota())
"""
Herencia:
Una clase base define un comportamiento general, y las clases hijas
heredan atributos/métodos y pueden modificarlos.
"""

class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def encender(self):
        return "El vehículo está encendido."


class Carro(Vehiculo):
    # Hereda el constructor de Vehiculo (marca)
    def tocar_bocina(self):
        return "Beep beep!"


class Moto(Vehiculo):
    def tocar_bocina(self):
        return "Piiiip!"


# Ejemplo de uso
carro = Carro("Toyota")
moto = Moto("Honda")

print(carro.marca, "-", carro.tocar_bocina())
print(moto.marca, "-", moto.tocar_bocina())
"""
Polimorfismo:
El mismo método ("hablar") produce diferentes comportamientos según el objeto.
"""

class Persona:
    def hablar(self):
        return "Hola, soy una persona."


class Robot:
    def hablar(self):
        return "Saludos. Soy un robot."


def presentar(objeto):
    # Esta función funciona con ambos objetos, sin saber su tipo
    print(objeto.hablar())


# Ejemplo de uso
presentar(Persona())
presentar(Robot())
