#!/usr/bin/env python3
"""Margine a coperto con lo sconto TheFork e quota di clienti nuovi per andare in pari.

Valori a persona e netti IVA. Lo sconto si applica al cibo, non a bevande e coperto.
Pareggio = 1 - margine TheFork / margine pieno.
"""
import argparse


def margini(cibo, altro, fc_pct, commissione, sconto_pct):
    costo = cibo * fc_pct / 100
    pieno = cibo + altro - costo
    thefork = cibo * (1 - sconto_pct / 100) + altro - costo - commissione
    return pieno, thefork


def pareggio(pieno, thefork):
    """Quota minima (0-1) di coperti nuovi; None se il coperto TheFork non lascia margine."""
    if pieno <= 0 or thefork <= 0:
        return None
    return max(0.0, 1 - thefork / pieno)


def testo(p):
    return "mai (margine zero o negativo)" if p is None else f"{p * 100:.0f}%"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--cibo", type=float, required=True, help="spesa in cibo a persona, netto IVA")
    a.add_argument("--altro", type=float, default=0, help="bevande e coperto a persona, netto IVA")
    a.add_argument("--food-cost", type=float, required=True, help="food cost %% sul cibo a prezzo pieno")
    a.add_argument("--commissione", type=float, required=True, help="commissione TheFork in euro a coperto")
    a.add_argument("--sconti", default="50,30,20", help="percentuali separate da virgola")
    x = a.parse_args()
    if x.cibo <= 0 or min(x.altro, x.food_cost, x.commissione) < 0:
        a.error("cibo deve essere maggiore di zero, gli altri valori non negativi")
    sconti = [float(s) for s in x.sconti.split(",")]
    print(f"Margine a prezzo pieno: {margini(x.cibo, x.altro, x.food_cost, 0, 0)[0]:.2f} euro a coperto\n")
    print("Sconto | Margine TheFork | Nuovi per andare in pari")
    for s in sconti:
        p, t = margini(x.cibo, x.altro, x.food_cost, x.commissione, s)
        print(f"{s:5.0f}% | {t:10.2f} euro | {testo(pareggio(p, t))}")
    print("\nPareggio al variare del food cost")
    print("Food cost | " + " | ".join(f"-{s:.0f}%" for s in sconti))
    for fc in (30, 40, 45, 50):
        print(f"{fc:8d}% | " + " | ".join(testo(pareggio(*margini(x.cibo, x.altro, fc, x.commissione, s))) for s in sconti))


if __name__ == "__main__":
    main()
