from dataclasses import dataclass

@dataclass
class Magazzino:  #class magazzino
    id: int
    nome: str
    citta: str
    superficie: int
    capienza: int
    attivo: bool

    def __str__(self):
        return f"{self.nome} ({self.citta})"

    def __hash__(self):
        return hash(self.id)