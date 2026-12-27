"""Simula quatro semanas completas de produção em uma confeitaria."""
import argparse


def semana(numero, produtos=5):
    """Retorna volumes dos dias úteis e do fim de semana, respectivamente."""
    if numero not in range(1, 5) or produtos < 1:
        raise ValueError("Informe semana de 1 a 4 e quantidade positiva de produtos.")
    util, fim = (5, 8) if numero <= 2 else (3, 5)
    return 5 * util * produtos, 2 * fim * produtos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--produtos", type=int, default=5)
    quantidade = parser.parse_args().produtos
    if quantidade < 1:
        parser.error("Use ao menos um produto.")
    total = 0
    for n in range(1, 5):
        uteis, fim = semana(n, quantidade)
        total += uteis + fim
        print(f"Semana {n} | dias úteis {uteis} | fim de semana {fim} | total {uteis + fim}")
    print(f"Plano de 28 dias | {total} unidades")
