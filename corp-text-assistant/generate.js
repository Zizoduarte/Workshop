import "node:process";
import OpenAI from "openai";
import { buildSystemPrompt, buildUserPrompt, normalizeInputs } from "./src/buildPrompt.js";

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith("--")) continue;
    const key = a.slice(2);
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) {
      args[key] = true;
    } else {
      args[key] = next;
      i++;
    }
  }
  return args;
}

function requireOneOf(value, allowed, name) {
  if (!allowed.includes(value)) {
    const msg = `${name} inválido: "${value}". Use um de: ${allowed.join(", ")}`;
    throw new Error(msg);
  }
}

async function main() {
  const args = parseArgs(process.argv);
  const inputs = normalizeInputs(args);

  const allowedTipos = ["email", "resumo-reuniao", "whatsapp", "aviso"];
  if (!inputs.tipo) {
    throw new Error(`Você precisa passar --tipo (${allowedTipos.join(", ")})`);
  }
  requireOneOf(inputs.tipo, allowedTipos, "tipo");

  const allowedTons = ["formal", "neutro", "amigavel", "urgente"];
  requireOneOf(inputs.tom, allowedTons, "tom");

  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) {
    throw new Error("Faltou OPENAI_API_KEY no ambiente. Crie um .env (baseado no .env.example) e exporte as variáveis.");
  }

  const model = process.env.OPENAI_MODEL || "gpt-4.1-mini";
  const client = new OpenAI({ apiKey });

  const system = buildSystemPrompt(inputs);
  const user = buildUserPrompt(inputs);

  const resp = await client.responses.create({
    model,
    input: [
      { role: "system", content: system },
      { role: "user", content: user }
    ],
    temperature: inputs.tom === "urgente" ? 0.4 : 0.6
  });

  const text =
    resp.output_text?.trim?.() ||
    "";

  if (!text) {
    throw new Error("Não consegui extrair texto da resposta do modelo.");
  }

  process.stdout.write(text + "\n");
}

main().catch((err) => {
  process.stderr.write(`Erro: ${err?.message || String(err)}\n`);
  process.exitCode = 1;
});

