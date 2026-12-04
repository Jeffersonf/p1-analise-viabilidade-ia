# P1 — Análise de Viabilidade de IA para Atendimento Educacional Digital

Análise técnica, experimentação controlada de prompts e recomendação fundamentada sobre onde, como e sob quais condições uma instituição de ensino digital deve — ou não deve — utilizar inteligência artificial (LLM) no atendimento de mensagens de estudantes.

- **Autor:** Jefferson F.
- **Memorando técnico (artefato principal):** [MEMORANDO_TECNICO.md](./MEMORANDO_TECNICO.md)
- **Roteiro do vídeo de apresentação:** [ROTEIRO_VIDEO.md](./ROTEIRO_VIDEO.md)
- **Vídeo de apresentação (YouTube não listado):** `[ADICIONAR_LINK_DO_VIDEO_NO_YOUTUBE_AQUI]` *(preencher após gravação e publicação no YouTube com legendas revisadas)*

---

## Resumo do caso e objetivo

Uma instituição de ensino digital recebe milhares de mensagens mensais (matrícula, documentos, pagamentos, calendário acadêmico, revisão de notas, acesso ao AVA e solicitações administrativas) e avalia adotar IA para classificar, encaminhar, redigir rascunhos, enviar respostas automáticas e apoiar decisões acadêmicas/financeiras.

O objetivo deste projeto é **avaliar a viabilidade técnica, ética e legal (LGPD) antes de construir qualquer sistema**, gerando evidências experimentais com casos **100% fictícios** para sustentar onde usar IA com supervisão humana, onde usar soluções sem IA (FAQ/regras/formulário) e onde não implementar.

## Estrutura dos arquivos

- [MEMORANDO_TECNICO.md](./MEMORANDO_TECNICO.md): memorando completo para a direção (resumo executivo, funcionalidades, limitações de LLMs, prompts, testes, riscos/LGPD, recomendações e piloto).
- [ANALISE_BASICA.md](./ANALISE_BASICA.md): decomposição do fluxo atual e análise inicial de 4 funcionalidades (`p1-basico`).
- [CRITERIOS_AVALIACAO.md](./CRITERIOS_AVALIACAO.md): critérios CR1–CR5 definidos antes dos experimentos comparativos.
- [ANALISE_INTERMEDIARIA.md](./ANALISE_INTERMEDIARIA.md): comparação controlada entre `v1`, `v2` e `v3` (`p1-intermediario`).
- `prompts/`: versões iteradas [`prompt_v1.txt`](./prompts/prompt_v1.txt), [`prompt_v2.txt`](./prompts/prompt_v2.txt) e [`prompt_v3.txt`](./prompts/prompt_v3.txt).
- `experimentos/`:
  - [`executar_experimentos.py`](./experimentos/executar_experimentos.py): script auxiliar para rodar os prompts contra os casos fictícios.
  - [`casos_basico.json`](./experimentos/casos_basico.json) e [`casos_teste.json`](./experimentos/casos_teste.json): conjuntos de 3 e 10 casos fictícios.
  - [`resultados_v1.md`](./experimentos/resultados_v1.md), [`resultados_v1_10casos.md`](./experimentos/resultados_v1_10casos.md), [`resultados_v2_10casos.md`](./experimentos/resultados_v2_10casos.md) e [`resultados_v3_10casos.md`](./experimentos/resultados_v3_10casos.md).

## Ferramentas utilizadas

- **Python 3.13.12** (compatível com `>=3.11`)
- **Google Gemini API** via SDK oficial `google-genai==3.7.0` (modelo `gemini-4-hydrogen`)
- `python-dotenv==1.2.4` (para leitura de `GEMINI_API_KEY` via `.env` local, nunca versionado)
- **Git & GitHub** com marcos `p1-basico`, `p1-intermediario` (PR #1) e `p1-avancado` (PR #2)

## Como reproduzir os experimentos (opcional)

1. Clone o repositório e crie o ambiente virtual:
   ```bash
   git clone https://github.com/Jeffersonf/p1-analise-viabilidade-ia.git
   cd p1-analise-viabilidade-ia
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Copie `.env.example` para `.env` e informe sua `GEMINI_API_KEY`.
3. Execute qualquer versão de prompt sobre os 10 casos fictícios:
   ```bash
   python experimentos/executar_experimentos.py --prompt prompts/prompt_v3.txt --cases experimentos/casos_teste.json --out experimentos/resultados_v3_reproduzido.md
   ```
