import { STYLE_GUIDE, TYPE_HINTS } from "./styleGuide.js";

function compactLines(s) {
  return String(s || "")
    .split("\n")
    .map((l) => l.trimEnd())
    .join("\n")
    .trim();
}

export function normalizeInputs(raw) {
  const tipo = (raw.tipo || "").trim();
  const tom = (raw.tom || "neutro").trim();
  const idioma = (raw.idioma || "pt-BR").trim();
  const publico = (raw.publico || "").trim();
  const objetivo = (raw.objetivo || "").trim();
  const contexto = (raw.contexto || "").trim();
  const assinatura = (raw.assinatura || "").trim();

  const topicosList = String(raw.topicos || "")
    .split(";")
    .map((t) => t.trim())
    .filter(Boolean);

  return {
    tipo,
    tom,
    idioma,
    publico,
    objetivo,
    contexto,
    assinatura,
    topicos: topicosList
  };
}

export function buildSystemPrompt({ tipo, idioma, tom }) {
  const typeHint = TYPE_HINTS[tipo] || "";
  return compactLines(`
${STYLE_GUIDE}

Restrições adicionais:
- Idioma: ${idioma}
- Tom de voz: ${tom}

Dicas específicas do tipo:
${typeHint}

Você deve retornar APENAS o texto final pronto para uso, sem explicações.
  `);
}

export function buildUserPrompt(inputs) {
  const { tipo, publico, objetivo, contexto, topicos, assinatura } = inputs;

  const topicosBlock =
    topicos?.length > 0 ? topicos.map((t) => `- ${t}`).join("\n") : "(não informado)";

  return compactLines(`
Gere um texto do tipo: ${tipo}

Público-alvo: ${publico || "(não informado)"}
Objetivo: ${objetivo || "(não informado)"}
Contexto adicional: ${contexto || "(não informado)"}

Tópicos/instruções:
${topicosBlock}

Assinatura (se aplicável):
${assinatura || "(não informado)"}
  `);
}

