from src.kayttoliittyma import Erotus, Kumoa, Nollaus, Summa
from src.sovelluslogiikka import Sovelluslogiikka


def tarkista_kumoa():
    logiikka = Sovelluslogiikka(10)
    kumoa = Kumoa()

    summa = Summa(logiikka, lambda: 4)
    summa.suorita()
    assert logiikka.arvo() == 14
    kumoa.aseta_edellinen_komento(summa)
    kumoa.suorita()
    assert logiikka.arvo() == 10
    kumoa.suorita()
    assert logiikka.arvo() == 10

    erotus = Erotus(logiikka, lambda: 3)
    erotus.suorita()
    assert logiikka.arvo() == 7
    erotus.kumoa()
    assert logiikka.arvo() == 10

    nollaus = Nollaus(logiikka)
    nollaus.suorita()
    assert logiikka.arvo() == 0
    nollaus.kumoa()
    assert logiikka.arvo() == 10


if __name__ == "__main__":
    tarkista_kumoa()
