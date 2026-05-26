# Corp Text Assistant (protótipo)

Assistente de IA Generativa para **e-mails**, **resumos de reunião**, **mensagens de WhatsApp corporativo** e **avisos institucionais**, a partir de inputs simples (tópicos, público, tom, objetivo).

## O que este protótipo entrega

- Geração de textos com **identidade organizacional** (guia de estilo fixo)
- Inputs simples via CLI (linha de comando)
- Saída pronta para copiar/colar

## Requisitos

- Node.js 18+ (ou 20+)
- Chave de API (OpenAI compatível)

## Como rodar

1) Entre na pasta:

```bash
cd corp-text-assistant
```

2) Instale dependências:

```bash
npm install
```

3) Configure variáveis de ambiente:

```bash
cp .env.example .env
```

Edite o `.env` e preencha `OPENAI_API_KEY`.

4) Gere um texto:

```bash
npm run generate -- --tipo email --tom formal --idioma pt-BR --publico "colaboradores" --topicos "Prazo do envio da documentação; Reforçar canal oficial; Agradecer"
```

## Entradas (parâmetros)

- `--tipo`: `email` | `resumo-reuniao` | `whatsapp` | `aviso`
- `--tom`: `formal` | `neutro` | `amigavel` | `urgente`
- `--idioma`: ex. `pt-BR`
- `--publico`: ex. `liderancas`, `colaboradores`, `time X`
- `--topicos`: lista separada por `;` (ex. `"Ponto 1; Ponto 2; Ponto 3"`)
- opcionais: `--contexto`, `--objetivo`, `--assinatura`

## Próximos passos (se você quiser evoluir)

- Colocar isso em um formulário (Notion/Typeform) + automação (Zapier/Make)
- Criar biblioteca de “vozes” por área (RH, TI, Comunicação, Diretoria)
- Guardar histórico e templates aprovados (base de conhecimento)

