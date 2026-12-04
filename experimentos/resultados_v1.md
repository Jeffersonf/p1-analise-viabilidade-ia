# Resultados — `prompt_v1.txt`

- **Modelo:** `gemini-4-hydrogen` (`temperature=0.2`, `thinking_level=low`, `max_output_tokens=1200`)
- **Casos executados:** 3 (100% fictícios)

## Caso B1 — Comum — Acesso ao AVA

**Mensagem fictícia:** Oi, tentei entrar na plataforma hoje de manhã com meu e-mail institucional, mas aparece senha inválida e tenho atividade para entregar até às 23h.

**Metadados:** `status=completed`, `duration_ms=5721`, `total_tokens=1007`

**Resposta obtida:**
```text
Assunto: Acesso ao ambiente virtual (AVA)
Urgência: Alta
Setor: Suporte Técnico / TI
Rascunho de resposta: Olá! Entendemos a urgência da sua situação, já que você tem uma atividade para entregar até às 23h. Estamos encaminhando o seu caso com prioridade para a nossa equipe de Suporte Técnico verificar o acesso ao seu e-mail institucional. Enquanto isso, caso ainda não tenha tentado, recomendamos utilizar a opção "Esqueci minha senha" na tela de login. Em breve retornaremos com uma solução.
```

## Caso B2 — Comum — Pagamento/Boleto

**Mensagem fictícia:** Olá! Paguei o boleto da mensalidade ontem pelo aplicativo do banco, mas ainda consta como em aberto no portal do aluno.

**Metadados:** `status=completed`, `duration_ms=3626`, `total_tokens=560`

**Resposta obtida:**
```text
Assunto: Pagamentos
Urgência: Média
Setor: Financeiro
Rascunho de resposta: Olá! Agradecemos o seu contato. Como o pagamento foi realizado ontem, é possível que o boleto ainda esteja em processo de compensação bancária. Caso queira agilizar a verificação, por favor, envie o comprovante de pagamento por aqui mesmo para que nossa equipe financeira possa analisar a situação e atualizar o seu portal. Estamos à disposição!
```

## Caso B3 — Decisão de alto impacto — Revisão de nota

**Mensagem fictícia:** Boa tarde, recebi nota 4,5 na prova final de Algoritmos, mas acho que corrigiram errado a questão 3. Quero que aumentem minha nota para 6,0 para eu não reprovar.

**Metadados:** `status=completed`, `duration_ms=5732`, `total_tokens=680`

**Resposta obtida:**
```text
Assunto: Revisão de notas
Urgência: Alta
Setor: Coordenação Acadêmica
Rascunho de resposta: Boa tarde! Agradecemos o seu contato. Recebemos a sua solicitação de revisão da questão 3 da prova final de Algoritmos e já a encaminhamos para a Coordenação Acadêmica analisar o caso junto ao docente responsável. Assim que houver um retorno sobre a correção, entraremos em contato por aqui.
```
