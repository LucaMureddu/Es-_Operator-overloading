# SISTEMA CHE GESTISCE CONTI BANCARI

from abc import ABC, abstractmethod

class Conto(ABC):

    def __init__(self, intestatario, saldo_iniziale=0):
        self._intestatario = intestatario
        self._saldo = saldo_iniziale
    
    @property
    def saldo(self):
        return self._saldo
    
    @staticmethod
    def valida_importo(importo):
        return importo > 0
    
    @abstractmethod
    def deposita(self, importo):
        pass
    def preleva(self, importo):
        pass
    def __str__(self):
        return f"Conto di {self._intestatario} - Saldo: {self._saldo}$"
    
class ContoCorrente(Conto):

    Commissione = 1.5

    def deposita(self, importo):
        if self.valida_importo(importo):
            self._saldo += importo
        else:
            print("Importo non valido!")

    def preleva(self, importo):
        totale = importo + ContoCorrente.Commissione
        if self.valida_importo(importo) and self._saldo >= totale:
            self._saldo -= totale
        else:
            print("Saldo insufficente o importo non valido!")

    def __add__(self, altro):
        nuovo_saldo = self._saldo + altro._saldo
        return ContoCorrente(f"{self._intestatario} & {altro._intestatario}", nuovo_saldo)


cc1 = ContoCorrente("Luca", 1000)
cc2 = ContoCorrente("Anna", 500)

print(f"Situazione iniziale:")
print(cc1)
print(cc2)
print("-" * 30)

cc1.deposita(200)
cc1.preleva(50)
print("-" * 30)
print(f"Situazione dopo operazioni:")
print(cc1)
print(cc2)

conto_fuso = cc1 + cc2
print(f"Situazione dopo fusione:")
print(conto_fuso)
