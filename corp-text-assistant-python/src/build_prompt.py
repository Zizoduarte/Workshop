from __future__ import annotations

from dataclasses import dataclass

from .style_guide import STYLE_GUIDE, TYPE_HINTS


def _compact_lines(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines()).strip()


@dataclass
class Inputs:
    tipo: str
    tom: str = "neutro"
    idioma: str = "pt-BR"
    publico: str = ""
    objetivo: str = ""
    contexto: str = ""
    assinatura: str = ""
    topicos: list[str] | None = None


def normalize_inputs(raw: dict[str, str]) -> Inputs:
    topicos_raw = raw.get("topicos", "") or ""
    topicos = [t.strip() for t in topicos_raw.split(";") if t.strip()]

    return Inputs(
        tipo=(raw.get("tipo") or "").strip(),
        tom=(raw.get("tom") or "neutro").strip(),
        idioma=(raw.get("idioma") or "pt-BR").strip(),
        publico=(raw.get("publico") or "").strip(),
        objetivo=(raw.get("objetivo") or "").strip(),
        contexto=(raw.get("contexto") or "").strip(),
        assinatura=(raw.get("assinatura") or "").strip(),
        topicos=topicos,
    )


def build_system_prompt(inputs: Inputs) -> str:
    type_hint = TYPE_HINTS.get(inputs.tipo, "")
    return _compact_lines(
        f"""
{STYLE_GUIDE}

Restrições adicionais:
- Idioma: {inputs.idioma}
- Tom de voz: {inputs.tom}

Dicas específicas do tipo:
{type_hint}

Você deve retornar APENAS o texto final pronto para uso, sem explicações.
"""
    )


def build_user_prompt(inputs: Inputs) -> str:
    topicos = inputs.topicos or []
    topicos_block = (
        "\n".join(f"- {t}" for t in topicos) if topicos else "(não informado)"
    )

    return _compact_lines(
        f"""
Gere um texto do tipo: {inputs.tipo}

Público-alvo: {inputs.publico or "(não informado)"}
Objetivo: {inputs.objetivo or "(não informado)"}
Contexto adicional: {inputs.contexto or "(não informado)"}

Tópicos/instruções:
{topicos_block}

Assinatura (se aplicável):
{inputs.assinatura or "(não informado)"}
"""
    )
