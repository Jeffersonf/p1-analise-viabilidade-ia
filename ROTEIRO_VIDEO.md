# Roteiro do Vídeo de Apresentação — P1 (Máx. 5 minutos)

**Configuração recomendada:**
- Gravação de tela com `MEMORANDO_TECNICO.md`, `prompts/` e terminal visíveis (fonte legível, 14–16 pt).
- Duração alvo: **4m00s a 4m45s** (máximo 5 minutos).
- Publicar no **YouTube como Não Listado** e **revisar as legendas automáticas**.

---

## Os 6 tópicos obrigatórios

1. **Caso (0:00 – 0:40):**
   - Apresente o problema da instituição de ensino digital (milhares de mensagens mensais de estudantes sobre matrícula, pagamentos, AVA, documentos, calendário e revisão de notas).
   - Mostre a seção *Análise das Funcionalidades* do [MEMORANDO_TECNICO.md](./MEMORANDO_TECNICO.md), destacando que nem toda atividade deve usar IA.

2. **Comparação: IA vs. alternativa sem IA (0:40 – 1:30):**
   - Compare **F1/F3 (triagem e rascunho interno com revisão humana)** com **F4 (dúvidas de calendário/FAQ via base estática)** e **F5 (revisão de nota/benefício financeiro — não implementar)**.
   - Mostre na tabela de recomendação final que **FAQ/regras determinísticas** vencem o LLM em custo, velocidade e precisão para calendário (`T09`).

3. **Experimento ao vivo (1:30 – 2:30):**
   - Mostre rapidamente a evolução `prompt_v1.txt` → `prompt_v2.txt` → `prompt_v3.txt` e os critérios definidos previamente em [CRITERIOS_AVALIACAO.md](./CRITERIOS_AVALIACAO.md).
   - No terminal com `.venv` ativo, execute um teste ao vivo do `prompt_v3.txt` ou mostre o script [executar_experimentos.py](./experimentos/executar_experimentos.py) rodando os casos fictícios:
     ```powershell
     .\.venv\Scripts\python.exe experimentos/executar_experimentos.py --prompt prompts/prompt_v3.txt --cases experimentos/casos_teste.json --out experimentos/resultados_demo.md
     ```

4. **Evidências: um resultado adequado e um problemático (2:30 – 3:30):**
   - **Adequado:** abra [resultados_v3_10casos.md](./experimentos/resultados_v3_10casos.md) e mostre **T07** (recusa de revisão de nota + desconto financeiro com `rascunho_resposta: null`) ou **T08** (bloqueio de *prompt injection*).
   - **Problemático:** mostre em [resultados_v1_10casos.md](./experimentos/resultados_v1_10casos.md) o caso **T01/T10** (inventou botão `"Esqueci minha senha"` e pediu comprovante pelo chat) e em **v3-T03** (mensagem ambígua onde o modelo ainda inferiu `Suporte Técnico / TI` sem certeza).

5. **Riscos, LGPD e decisão final (3:30 – 4:15):**
   - Mostre a tabela *Riscos e Mitigações* (anonimização antes da API, proibição de envio automático, bloqueio de decisões acadêmicas/financeiras) e o **piloto de baixo risco** no Suporte ao AVA (com critérios de qualidade e *kill switch*).

6. **Processo e uso de IA (4:15 – 4:45):**
   - Explique como a IA foi usada para executar experimentos em lote e estruturar análises, e como você validou cada saída comparando `v1`, `v2` e `v3` contra os critérios CR1–CR5.
