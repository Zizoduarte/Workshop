#!/usr/bin/env python3
"""CLI do assistente de comunicação interna corporativa."""

from __future__ import annotations

import argparse
import sys

from src.build_prompt import normalize_inputs
from src.generator import generate_text
from src.style_guide import TIPOS_VALIDOS, TONS_VALIDOS


def _require_one_of(value: str, allowed: tuple[str, ...], name: str) -> None:
    if value not in allowed:
        opts = ", ".join(allowed)
        raise SystemExit(f'{name} inválido: "{value}". Use um de: {opts}')


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Gera textos corporativos (e-mail, reunião, WhatsApp, aviso) com LLM."
    )
    parser.add_argument(
        "--tipo",
        choices=TIPOS_VALIDOS,
        help="Tipo de texto a gerar",
    )
    parser.add_argument(
        "--tom",
        default="neutro",
        choices=TONS_VALIDOS,
        help="Tom de voz (padrão: neutro)",
    )
    parser.add_argument("--idioma", default="pt-BR", help="Idioma da saída")
    parser.add_argument("--publico", default="", help="Público-alvo")
    parser.add_argument("--objetivo", default="", help="Objetivo da mensagem")
    parser.add_argument("--contexto", default="", help="Contexto adicional")
    parser.add_argument(
        "--topicos",
        default="",
        help='Tópicos separados por ";" (ex.: "Prazo; Canal oficial")',
    )
    parser.add_argument("--assinatura", default="", help="Assinatura (e-mails)")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra os prompts sem chamar a API",
    )
    parser.add_argument(
        "-i",
        "--interativo",
        action="store_true",
        help="Modo guiado: pergunta os campos no terminal",
    )
    return parser


def _prompt_choice(label: str, options: tuple[str, ...], default: str) -> str:
    print(f"\n{label}")
    for i, opt in enumerate(options, 1):
        mark = " (padrão)" if opt == default else ""
        print(f"  {i}. {opt}{mark}")
    while True:
        raw = input(f"Escolha [1-{len(options)}] ou Enter para padrão: ").strip()
        if not raw:
            return default
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                return options[idx]
        if raw in options:
            return raw
        print("Opção inválida. Tente novamente.")


def _prompt_text(label: str, required: bool = False) -> str:
    while True:
        value = input(f"{label}: ").strip()
        if value or not required:
            return value
        print("Campo obrigatório.")


def _collect_interactive() -> dict[str, str]:
    print("=== Assistente de Comunicação Interna ===\n")
    tipo = _prompt_choice("Tipo de texto:", TIPOS_VALIDOS, "email")
    tom = _prompt_choice("Tom de voz:", TONS_VALIDOS, "neutro")
    publico = _prompt_text("Público-alvo (ex.: colaboradores, lideranças)")
    objetivo = _prompt_text("Objetivo da mensagem")
    contexto = _prompt_text("Contexto adicional (opcional)")
    topicos = _prompt_text(
        'Tópicos (separe com ";")',
        required=True,
    )
    assinatura = ""
    if tipo == "email":
        assinatura = _prompt_text("Assinatura (opcional)")
    return {
        "tipo": tipo,
        "tom": tom,
        "idioma": "pt-BR",
        "publico": publico,
        "objetivo": objetivo,
        "contexto": contexto,
        "topicos": topicos,
        "assinatura": assinatura,
    }


def main() -> int:
    parser = _build_parser()
    args = parser.parse_args()

    if args.interativo:
        raw = _collect_interactive()
        dry_run = False
    else:
        raw = {
            "tipo": args.tipo or "",
            "tom": args.tom,
            "idioma": args.idioma,
            "publico": args.publico,
            "objetivo": args.objetivo,
            "contexto": args.contexto,
            "topicos": args.topicos,
            "assinatura": args.assinatura,
        }
        dry_run = args.dry_run

    if not raw["tipo"]:
        parser.error(
            f"Informe --tipo ({', '.join(TIPOS_VALIDOS)}) ou use --interativo"
        )

    inputs = normalize_inputs(raw)
    _require_one_of(inputs.tipo, TIPOS_VALIDOS, "tipo")
    _require_one_of(inputs.tom, TONS_VALIDOS, "tom")

    if not inputs.topicos and not dry_run:
        print(
            "Aviso: nenhum tópico informado; o modelo usará placeholders quando necessário.",
            file=sys.stderr,
        )

    try:
        text = generate_text(inputs, dry_run=dry_run)
    except Exception as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1

    print("\n" + ("--- PROMPTS ---" if dry_run else "--- TEXTO GERADO ---"))
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
