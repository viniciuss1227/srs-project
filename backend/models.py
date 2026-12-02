from sqlalchemy import Column, Integer, String, DateTime, Float
from datetime import datetime, timedelta
from .database import Base

class Card(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True, index=True)
    frente = Column(String)
    verso = Column(String)
    intervalo = Column(Integer, default=0) 
    facilidade = Column(Float, default=2.5)
    proxima_revisao = Column(DateTime, default=datetime.now)
    total_revisoes = Column(Integer, default=0)
    acertos = Column(Integer, default=0)
    

    def calcular_proxima_revisao(self, dificuldade: int):
        if dificuldade == 0: # AGAIN
            self.intervalo = 1
            self.facilidade = max(1.3, round(self.facilidade - 0.2, 2))

        elif dificuldade == 1: # HARD
            self.intervalo = max(1, round(self.intervalo * 1.3))
            self.facilidade = max(1.3, round(self.facilidade - 0.15, 2))

        elif dificuldade == 2: # GOOD
            self.intervalo = max(1, round(self.intervalo * self.facilidade))

        elif dificuldade == 3: # EASY
            self.intervalo = max(1, round(self.intervalo * self.facilidade * 1.3))
            self.facilidade = round(self.facilidade + 0.15, 2)

        if dificuldade == 0:
            self.acertos = 0
        else:
            self.acertos += 1
                 
        self.proxima_revisao = datetime.now() + timedelta(days=self.intervalo)
        self.total_revisoes += 1