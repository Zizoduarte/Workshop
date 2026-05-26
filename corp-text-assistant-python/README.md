# Corp Text Assistant — protótipo Python

Assistente de **IA generativa** para comunicação interna: gera **e-mails**, **resumos de reunião**, **mensagens de WhatsApp corporativo** e **avisos institucionais** a partir de inputs simples (tópicos, tipo, tom, público).

A solução usa **prompt engineering** (guia de estilo + dicas por tipo de texto) sobre um LLM compatível com a API OpenAI.

## Arquitetura

```mermaid
flowchart LR
  A[CLI / modo interativo] --> B[normalize_inputs]
  B --> C[build_system_prompt]
  B --> D[build_user_prompt]
  C --> E[OpenAI Chat Completions]
  D --> E
  E --> F[Texto pronto para copiar]
```

| Módulo | Função |
|--------|--------|
| `src/style_guide.py` | Identidade organizacional e formatos por tipo |
| `src/build_prompt.py` | Montagem dos prompts (system + user) |
| `src/generator.py` | Chamada ao modelo e temperatura por tom |
| `generate.py` | Interface de linha de comando |

## Requisitos

- Python 3.10+
- Chave de API OpenAI (ou provedor compatível)

## Instalação

```bash
cd corp-text-assistant-python
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edite .env e defina OPENAI_API_KEY
```

## Uso

### Exemplo rápido (e-mail formal)

```bash
python generate.py \
  --tipo email \
  --tom formal \
  --publico "colaboradores" \
  --objetivo "Lembrar prazo de envio de documentação" \
  --topicos "Prazo até sexta-feira; Canal: RH no Teams; Agradecer a colaboração" \
  --assinatura "Equipe de RH"
```

### Resumo de reunião

```bash
python generate.py \
  --tipo resumo-reuniao \
  --tom neutro \
  --contexto "Reunião de alinhamento Q2" \
  --topicos "Meta de vendas aprovada; Campanha interna em junho; Responsável: Comunicação"
```

### WhatsApp corporativo

```bash
python generate.py \
  --tipo whatsapp \
  --tom amigavel \
  --publico "time comercial" \
  --topicos "Treinamento amanhã 9h; Sala 3; Confirmar presença no grupo"
```

### Aviso institucional

```bash
python generate.py \
  --tipo aviso \
  --tom urgente \
  --publico "todas as áreas" \
  --topicos "Manutenção do sistema sábado 8h-12h; Acesso indisponível; Dúvidas: TI"
```

### Modo interativo (demo / RH)

```bash
python generate.py --interativo
```

### Ver prompts sem gastar API (`--dry-run`)

```bash
python generate.py --dry-run \
  --tipo email --tom formal \
  --topicos "Teste de prompt"
```

## Parâmetros

| Parâmetro | Valores | Descrição |
|-----------|---------|-----------|
| `--tipo` | `email`, `resumo-reuniao`, `whatsapp`, `aviso` | Formato do texto |
| `--tom` | `formal`, `neutro`, `amigavel`, `urgente` | Tom de voz |
| `--idioma` | ex. `pt-BR` | Idioma da saída |
| `--publico` | texto livre | Destinatários |
| `--topicos` | itens separados por `;` | Conteúdo principal |
| `--objetivo`, `--contexto`, `--assinatura` | opcionais | Contexto extra |

## Prompt engineering (resumo)

1. **System prompt**: papel de assistente de comunicação interna + regras de identidade + tom + dicas do tipo.
2. **User prompt**: tipo, público, objetivo, contexto, tópicos e assinatura.
3. **Temperatura**: `0.4` para tom urgente (mais determinístico), `0.6` nos demais.

## Evolução sugerida

- API REST (FastAPI) + formulário web para o RH
- Templates por área (RH, TI, Comunicação)
- Integração Zapier/Notion para automação sem terminal
- RAG com políticas e comunicados aprovados da empresa

## Apresentação do protótipo

1. Mostrar `--dry-run` para explicar os prompts ao público técnico.
2. Rodar um caso real com `--interativo` para o RH.
3. Destacar ganho de tempo: minutos de redação → segundos com revisão humana.
