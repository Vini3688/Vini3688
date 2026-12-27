"""Classifica pendências pela distância até o vencimento."""
import argparse
import csv
from datetime import date
from pathlib import Path


def classificar(dias):
    if dias < 0:
        return "Em atraso"
    if dias == 0:
        return "Hoje"
    return "Próximos 6 dias" if dias <= 6 else "Futura"


def pendencias(linhas, hoje):
    fila = []
    for linha in linhas:
        estado = linha["status"].strip().lower()
        if estado == "concluída":
            continue
        if estado != "aberta":
            raise ValueError(f"Status desconhecido: {estado}")
        dias = (date.fromisoformat(linha["vencimento"]) - hoje).days
        fila.append((dias, linha["cliente"], linha["tarefa"]))
    return sorted(fila)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=date.fromisoformat, default=date.today())
    parser.add_argument("--arquivo", type=Path, default=Path(__file__).with_name("exemplo.csv"))
    args = parser.parse_args()
    with args.arquivo.open(encoding="utf-8-sig", newline="") as arquivo:
        fila = pendencias(csv.DictReader(arquivo), args.data)
    for dias, cliente, tarefa in fila:
        print(f"{classificar(dias)} ({dias:+d} dias) | {cliente} | {tarefa}")
    print("Atrasadas:", sum(d < 0 for d, *_ in fila))
    print("Vencem em 7 dias, incluindo hoje:", sum(0 <= d <= 6 for d, *_ in fila))
