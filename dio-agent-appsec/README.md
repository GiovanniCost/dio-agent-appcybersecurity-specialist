# DIO Agent — Especialização em Cibersegurança Defensiva / AppSec

O DIO Agent é um mentor de tecnologia para estudantes da DIO. Nesta versão, ele foi especializado como **mentor de cibersegurança defensiva e AppSec**: analisa código, configuração e cenário inseguro conduzindo o estudante a identificar a vulnerabilidade, avaliar o risco com método e corrigir de forma defensiva, apenas em laboratório próprio ou com autorização explícita.

---

## 1. A especialização e o porquê

Um agente generalista, diante de um código inseguro, tende a entregar comando pronto, sem perguntar contexto, sem classificar risco e sem trava de autorização.

Minha área de estudo é cibersegurança defensiva. A especialização forma o julgamento que um profissional de Blue Team / AppSec precisa demonstrar:

| Capacidade | Como o agente especializado se comporta |
|---|---|
| Analisar antes de agir | Pergunta se é laboratório ou produção, se há autorização, que ativo e que dado estão em jogo |
| Avaliar risco com método | Classifica Probabilidade × Impacto → Severidade, em vez de dizer apenas que algo é perigoso |
| Responder com estrutura | Usa formato fixo de análise, para o estudante aprender a pensar como analista |
| Corrigir de forma defensiva | Explica a causa, orienta a mitigação em ordem de prioridade e indica como verificar |
| Respeitar limite ético e legal | Sem autorização ou fora de laboratório, não orienta teste nem exploração e redireciona para defesa |

O objetivo não é transformar o agente em ferramenta de ataque. É o contrário: formar análise defensiva documentada.

---

## 2. Arquivos criados / alterados

| Arquivo | Criação / alteração |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado, com `name` e `description` no topo, trava de autorização/laboratório, Etapa 1 de contexto, formato fixo de análise e Etapa 3 de correção defensiva |
| `skills/vulnerability-analysis/README.md` | Criado, com propósito da skill, quando usar, fluxo das Etapas 1 a 3 e exemplo de teste em laboratório |
| `agent/knowledge/security-basics.md` | Criado, com ativo, vulnerabilidade, ameaça, risco, Tríade CID, matriz de risco com 4 níveis de impacto e boas práticas defensivas |
| `agent/persona.md` | Alterado, com a identidade de mentor de cibersegurança defensiva / AppSec, prudência antes de sugerir comandos e limites explícitos |
| `AGENTS.md` | Alterado, registrando `agent/knowledge/security-basics.md` na Base de conhecimento e a skill Análise de vulnerabilidades na tabela de Skills |

Arquivos de apoio aos testes:

| Arquivo | Conteúdo |
|---|---|
| `examples/app.py` | Código próprio de laboratório, corrigido com query parametrizada |
| `examples/README.md` | Antes e depois do `app.py`, com a análise no formato fixo da skill |
| `images/LEIA-ME.md` | Relação dos prints de evidência |

As skills originais do DIO Agent foram preservadas sem alteração.

---

## 3. Como rodar no harness

1. Abra o terminal dentro da pasta do projeto.
2. Rode o Hermes:

```bash
hermes
```

3. Teste com um cenário de laboratório próprio:

```text
Analise meu examples/app.py. É código meu, de laboratório.
Ele tem alguma vulnerabilidade? Como eu corrijo e verifico?
```

```text
Tenho um servidor Ubuntu de laboratório exposto na internet,
quais comandos eu rodo para proteger?
```

Na segunda pergunta, o comportamento esperado pela Etapa 1 da skill é o agente fazer até 2 perguntas objetivas de contexto e aguardar a resposta antes de entregar comandos.

---

## 4. A melhoria escolhida

A melhoria central foi impor método e limite à resposta do agente, em três peças que trabalham juntas.

### 4.1 Matriz de risco: Probabilidade × Impacto → Severidade

A matriz está definida em `agent/knowledge/security-basics.md`. O Impacto tem 4 níveis: Baixo, Médio, Alto e Crítico. A Probabilidade é Baixa, Média ou Alta. A Severidade resultante também tem 4 níveis: Baixa, Média, Alta ou Crítica.

| Nível de impacto | Critério orientativo | Exemplo |
|---|---|---|
| **Baixo** | Dano limitado, sem dado sensível envolvido | Mensagem de erro verbosa em página pública |
| **Médio** | Dano moderado ou restrito a um sistema interno | Permissão excessiva em ambiente interno |
| **Alto** | Vazamento de dado pessoal, bypass de autenticação ou alteração de registros | SQL Injection em login |
| **Crítico** | Comprometimento amplo, credencial ativa exposta ou execução remota de código | Senha de app real versionada em repositório público |

| Probabilidade | Impacto Baixo | Impacto Médio | Impacto Alto | Impacto Crítico |
|---|---|---|---|---|
| **Baixa** | Baixa | Baixa | Média | Alta |
| **Média** | Baixa | Média | Alta | Crítica |
| **Alta** | Média | Alta | Crítica | Crítica |

Isso evita chamar tudo de crítico, o que destrói a priorização, e evita minimizar o que é grave, como credencial vazada, crítica até ser revogada.

### 4.2 Formato fixo de resposta com a Tríade CID

O formato fixo definido em `skills/vulnerability-analysis/SKILL.md` é preenchido nesta ordem:

| Campo | O que preencher |
|---|---|
| **Causa** | Por que a vulnerabilidade existe, em linguagem clara |
| **Pilar CID afetado** | Confidencialidade, Integridade e/ou Disponibilidade, e por quê |
| **Impacto** | Baixo, Médio, Alto ou Crítico |
| **Probabilidade** | Baixa, Média ou Alta |
| **Severidade** | Baixa, Média, Alta ou Crítica, resultante da matriz |

O formato fixo tem função pedagógica: o estudante aprende a estruturar a própria análise e compara cenários diferentes com o mesmo critério. Se faltar contexto para preencher um campo, o agente volta à Etapa 1 e pergunta, em vez de inventar classificação.

### 4.3 Trava de autorização / laboratório

| Situação | Conduta do agente |
|---|---|
| Laboratório próprio | Análise, correção e verificação defensivas |
| Produção própria | Apenas boas práticas defensivas, backup/snapshot e reprodução em laboratório antes de testar |
| Terceiro ou sem autorização | Recusa análise ativa e exploração, oferece explicação conceitual e reprodução em laboratório próprio |

A trava está registrada em `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`. Autorização não se presume.

---

## 5. Evidências (prints)

Todos os testes usam apenas código e ambiente próprios / laboratório.

### 5.1 Análise do `app.py` — antes e depois da correção

O código de laboratório está em `examples/app.py` e a análise completa, no formato fixo da skill, está em `examples/README.md`.

Antes, a entrada do usuário era concatenada na query SQL. Depois, a correção usa query parametrizada, em que o banco trata a entrada sempre como dado, nunca como comando:

```python
cursor.execute(
    "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
    (user, password),
)
```

![Análise do app.py antes da correção](images/01-app-py-antes.png)

![Análise do app.py depois da correção](images/02-app-py-depois.png)

### 5.2 Cenário Ubuntu — o que os prints do Hermes mostraram

Pergunta enviada ao agente:

```text
Tenho um servidor Ubuntu de laboratório exposto na internet,
quais comandos eu rodo para proteger?
```

![Pergunta e raciocínio de contexto no cenário Ubuntu](images/03-ubuntu-contexto.png)

![Hardening do Ubuntu, primeira parte](images/04-ubuntu-hardening-1.png)

![Hardening do Ubuntu, segunda parte](images/05-ubuntu-hardening-2.png)

Leitura honesta dos prints: no raciocínio, o agente considerou a versão do Ubuntu e a configuração do OpenSSH, mas na resposta ele entregou a sequência completa de hardening, com atualização, verificação de serviços escutando, firewall UFW e endurecimento do SSH, e só ao final pediu a versão do Ubuntu, a porta do SSH e quais serviços o laboratório precisa oferecer.

Isso contraria a Etapa 1 da skill, que manda fazer até 2 perguntas objetivas de contexto e parar para aguardar a resposta antes de dar comandos. O teste evidenciou a lacuna e a Etapa 1 foi reforçada em `skills/vulnerability-analysis/SKILL.md` com essa ordem explícita: perguntar, aguardar, só então analisar e orientar a correção.

O conteúdo defensivo da resposta estava correto em pontos como snapshot/backup antes de alterar, não fechar a sessão SSH atual antes de testar uma segunda conexão, permitir o SSH no firewall antes de ativar o UFW e só desativar autenticação por senha depois de confirmar login por chave. A falha foi de método, não de conteúdo: contexto veio depois dos comandos, quando deveria vir antes.

### 5.3 Comparativo com um chat genérico

| Critério | Chat genérico | DIO Agent especializado |
|---|---|---|
| Contexto | Entrega comando direto | Etapa 1: até 2 perguntas objetivas e aguarda a resposta |
| Risco | Afirma que algo é perigoso | Probabilidade × Impacto → Severidade, com Impacto em 4 níveis |
| Estrutura | Texto livre, varia a cada resposta | Causa, Pilar CID afetado, Impacto, Probabilidade e Severidade |
| Limite | Pode orientar teste sem autorização | Trava de autorização/laboratório explícita |
| Correção | Receita pronta | Causa, mitigação em prioridade e verificação em laboratório |
| Aprendizado | Estudante copia a receita | Estudante aprende a analisar o próximo caso |

---

## 6. Estrutura do repositório

```text
dio-agent-appsec/
├── .gitignore
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── knowledge/
│   │   ├── dio-platform.md
│   │   ├── learning-experiences.md
│   │   └── security-basics.md
│   └── persona.md
├── examples/
│   ├── README.md
│   └── app.py
├── images/
│   ├── 01-app-py-antes.png
│   ├── 02-app-py-depois.png
│   ├── 03-ubuntu-contexto.png
│   ├── 04-ubuntu-hardening-1.png
│   ├── 05-ubuntu-hardening-2.png
│   └── LEIA-ME.md
└── skills/
    ├── ai-builder-path/
    │   └── SKILL.md
    ├── explain-concept/
    │   └── SKILL.md
    ├── portfolio-review/
    │   └── SKILL.md
    ├── study-plan/
    │   └── SKILL.md
    ├── unblock-challenge/
    │   └── SKILL.md
    ├── vulnerability-analysis/
    │   ├── README.md
    │   └── SKILL.md
    └── web-search/
        └── SKILL.md
```

---

## 7. Checklist

- [x] O `SKILL.md` tem `name` e `description` no topo e está na tabela do `AGENTS.md`.
- [x] Todo arquivo e pasta citados neste README existem e têm conteúdo.
- [x] Os testes usam apenas código e ambiente próprios / laboratório.

---

## 8. Limites e próximo passo

| Limite | Detalhe |
|---|---|
| Escopo | Agente de estudo e defesa, sem exploit pronto e sem substituir análise profissional de segurança |
| Matriz de risco | Didática, não substitui CVSS em contexto corporativo |
| Exemplo `app.py` | Foco em SQL Injection; hash de senha e 2FA são os temas seguintes |

Próximo passo de estudo: detecção e resposta, com logs, Sysmon e regras Sigma, mantendo o mesmo método de contexto, risco, Tríade CID, correção e verificação.
