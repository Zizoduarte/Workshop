from __future__ import annotations

import os

from dotenv import load_dotenv
from openai import OpenAI

from .build_prompt import Inputs, build_system_prompt, build_user_prompt


def temperature_for_tom(tom: str) -> float:
    return 0.4 if tom == "urgente" else 0.6


def generate_text(inputs: Inputs, *, dry_run: bool = False) -> str:
    load_dotenv()
    system = build_system_prompt(inputs)
    user = build_user_prompt(inputs)

    if dry_run:
        return _compact_lines(
            f"""
=== SYSTEM PROMPT ===
{system}

=== USER PROMPT ===
{user}
"""
        )

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Faltou OPENAI_API_KEY. Copie .env.example para .env e preencha a chave."
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=temperature_for_tom(inputs.tom),
    )

    text = (response.choices[0].message.content or "").strip()
    if not text:
        raise RuntimeError("Não foi possível extrair texto da resposta do modelo.")
    return text


def _compact_lines(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines()).strip()
