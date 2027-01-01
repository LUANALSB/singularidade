#!/usr/bin/env python3
"""Verifica o registro da Singularidade: expiração, medição vencida e placar.

Uso: python3 verificar.py [--hoje AAAA-MM-DD]
Saída: linhas de cobrança; sem pendência vencida, só o placar.
"""
import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPIRA_DIAS = 14


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoje", default=None, help="data de referência AAAA-MM-DD")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.hoje) if args.hoje else date.today()

    dados = json.loads((ROOT / "propostas.json").read_text(encoding="utf-8"))
    cobrancas = []
    for p in dados.get("propostas", []):
        if p.get("estado") == "pendente":
            idade = (hoje - date.fromisoformat(p["data"])).days
            if idade > EXPIRA_DIAS:
                cobrancas.append(f"EXPIRADA {p['id']}: pendente há {idade} dias, só volta com evidência nova.")
        if p.get("estado") == "aplicada" and p.get("prazo_medicao"):
            if hoje >= date.fromisoformat(p["prazo_medicao"]) and not p.get("resultado_medido"):
                cobrancas.append(
                    f"MEDIÇÃO VENCIDA {p['id']}: prazo {p['prazo_medicao']}, métrica: {p.get('metrica','?')}"
                )
    placar = dados.get("placar", {})
    print(
        "Placar Singularidade: aplicadas {aplicadas} × medidas {medidas} × funcionaram {funcionaram}".format(
            aplicadas=placar.get("aplicadas", 0),
            medidas=placar.get("medidas", 0),
            funcionaram=placar.get("funcionaram", 0),
        )
    )
    for c in cobrancas:
        print(c)
    if not cobrancas:
        print("Sem cobrança vencida.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
