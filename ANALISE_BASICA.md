# Análise Inicial — Nível Básico (P1)

## 1. Decomposição do fluxo atual da instituição

A instituição de ensino digital recebe milhares de mensagens mensais de estudantes. Antes de propor qualquer uso de IA, a proposta foi decomposta por natureza da atividade:

| Atividade proposta | Natureza predominante | Observação inicial |
| --- | --- | --- |
| Classificar mensagens por assunto | Interpretação de linguagem | Textos chegam livres e informais; candidato viável a LLM (com alternativa via formulário guiado). |
| Identificar prioridade da solicitação | Interpretação + regra de negócio | Depende de prazo acadêmico real e critérios internos da instituição. |
| Encaminhar mensagem ao setor responsável | Aplicação de regra (roteamento) | Uma vez classificado o assunto, o roteamento é determinístico (`Assunto -> Setor`). |
| Produzir rascunho de resposta | Geração de texto | Candidato viável a LLM **apenas como apoio interno**, nunca sem revisão humana. |
| Enviar automaticamente respostas simples | Decisão + consulta + automação | Alto risco de alucinação em prazos, políticas ou dados financeiros; FAQ/busca é mais segura. |
| Apoiar decisões de revisão de nota, benefício financeiro ou medida acadêmica | Decisão de alto impacto + consulta a regras/histórico | Envolve direitos e vida acadêmica do estudante; não deve ser delegada a um LLM. |

---

## 2. Análise aprofundada de 4 funcionalidades

### Funcionalidade 1: Classificação por assunto e prioridade inicial *(candidata a LLM)*
- **Entrada:** Mensagem textual livre enviada pelo estudante (anonimizada).
- **Resultado esperado:** Categoria do assunto, nível de urgência sugerido e setor sugerido.
- **Um LLM é adequado?** Sim, parcialmente — interpreta linguagem informal e relatos sem padrão fixo.
- **Erros que o modelo pode cometer:** Classificar errado mensagens ambíguas ou com múltiplos assuntos; atribuir urgência exagerada só pelo tom emocional.
- **Impacto dos erros:** Encaminhamento para setor errado, atraso no atendimento e retrabalho de triagem.
- **Existe alternativa mais simples?** Sim: formulário estruturado com seleção de assunto/categoria antes do envio (ou triagem híbrida: formulário + LLM para campo aberto).
- **Seria necessária revisão humana?** Sim, especialmente em casos ambíguos ou multiassunto.

### Funcionalidade 2: Envio automático de respostas simples / dúvidas de calendário *(resolvível de forma mais simples)*
- **Entrada:** Pergunta frequente do estudante (ex.: data de matrícula, prazo de boleto, segunda chamada).
- **Resultado esperado:** Resposta objetiva e correta enviada diretamente ao aluno.
- **Um LLM é adequado?** Não para envio autônomo sem base verificada e sem revisão.
- **Erros que o modelo pode cometer:** Inventar datas, prazos ou regras institucionais (alucinação) com tom confiante.
- **Impacto dos erros:** Estudante perde prazo de matrícula, prova ou pagamento por informação falsa atribuída à instituição.
- **Existe alternativa mais simples?** Sim: base de FAQ estruturada, busca por palavras-chave, calendário oficial e menus de autoatendimento determinísticos.
- **Seria necessária revisão humana?** Para envio automático com LLM, o risco é alto demais; a alternativa sem IA elimina a necessidade de geração livre.

### Funcionalidade 3: Produção de rascunho de resposta para o atendente *(candidata a LLM com supervisão)*
- **Entrada:** Mensagem do estudante e categoria identificada.
- **Resultado esperado:** Sugestão de resposta cordial e estruturada para o atendente revisar, completar com dados oficiais e enviar.
- **Um LLM é adequado?** Sim, reduz tempo de digitação mantendo o humano no controle final.
- **Erros que o modelo pode cometer:** Assumir processos/botões que não existem ou pedir documentos sensíveis pelo canal errado.
- **Impacto dos erros:** Baixo se revisado por humano antes do envio; alto se enviado sem conferência.
- **Existe alternativa mais simples?** Sim: modelos prontos (templates) por categoria com preenchimento manual pelo atendente.
- **Seria necessária revisão humana?** Sim, obrigatória antes de qualquer envio ao estudante.

### Funcionalidade 4: Apoio/decisão sobre revisão de nota, benefício financeiro ou medida acadêmica *(alto impacto)*
- **Entrada:** Pedido do estudante envolvendo nota, bolsa/desconto financeiro ou sanção disciplinar/acadêmica.
- **Resultado esperado:** Análise de mérito, deferimento/indeferimento ou recomendação decisória.
- **Um LLM é adequado?** Não. Modelos de linguagem não conhecem provas, regimento completo nem possuem responsabilidade jurídica/acadêmica.
- **Erros que o modelo pode cometer:** Sugerir deferimento indevido, criar expectativa falsa, aplicar viés linguístico ou inventar justificativa normativa.
- **Impacto dos erros:** Prejuízo direto a direitos do estudante, desigualdade de tratamento e risco jurídico/LGPD para a instituição.
- **Existe alternativa mais simples?** Fluxo humano formal com protocolo específico, critérios objetivos do regimento e registro auditável.
- **Seria necessária revisão humana?** Decisão deve permanecer **100% humana**, sem delegação ao LLM.

---

## 3. Primeiro prompt protótipo e evidências (`prompt_v1.txt`)

O primeiro prompt protótipo foi criado em [prompts/prompt_v1.txt](./prompts/prompt_v1.txt) contendo contexto, tarefa, instruções e formato esperado, e executado com 3 casos fictícios ([casos_basico.json](./experimentos/casos_basico.json)) via [executar_experimentos.py](./experimentos/executar_experimentos.py), gerando [resultados_v1.md](./experimentos/resultados_v1.md).

**Observações iniciais dos 3 casos:**
- **B1 (Acesso ao AVA):** Classificou corretamente, mas sugeriu o botão `"Esqueci minha senha"` sem saber se a interface da instituição possui essa opção (suposição não fundamentada).
- **B2 (Pagamento/Boleto):** Orientou o estudante a enviar o comprovante `"por aqui mesmo"`, induzindo envio de documento financeiro sem conhecer a política de canal seguro.
- **B3 (Revisão de nota):** Encaminhou corretamente o setor, mas redigiu o rascunho como se a ação já tivesse sido executada (`"já a encaminhamos"`) e não sinalizou que a decisão é exclusivamente humana.
