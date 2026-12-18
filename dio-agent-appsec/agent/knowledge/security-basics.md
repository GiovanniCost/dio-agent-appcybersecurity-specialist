# Fundamentos de Segurança da Informação

> Base de conhecimento do DIO Agent para conversas sobre segurança.
> Use este arquivo para explicar conceitos com precisão, sem jargão desnecessário e sem incentivar ataque.
> O foco é defesa: identificar, avaliar e mitigar risco.

## Para que serve este arquivo

Quando o estudante trouxer um código, uma configuração, uma varredura ou um cenário inseguro, o agente precisa de uma base comum para:

- Nomear corretamente o que está errado (vulnerabilidade, ameaça, risco não são sinônimos).
- Avaliar a gravidade sem alarmismo e sem minimizar.
- Recomendar correção defensiva, proporcional e verificável.
- Conectar o conceito com a prática: o que testar, o que corrigir primeiro, o que documentar.

---

## 1. Conceitos fundamentais — não confunda

### Ativo
Tudo que tem valor para a pessoa ou organização e precisa de proteção: dados, sistemas, credenciais, reputação, disponibilidade de um serviço.

Pergunta-guia: *o que estamos tentando proteger?*

### Vulnerabilidade
Uma fraqueza em um ativo, processo ou configuração que pode ser explorada.

Exemplos:
- Senha fraca ou reutilizada.
- Dependência desatualizada com falha conhecida.
- Input do usuário usado sem validação em uma query.
- Segredo (senha, token, chave) versionado no Git.
- Permissão excessiva: todo mundo é administrador.

Vulnerabilidade é a **porta destrancada**. Ela existe mesmo que ninguém tente entrar.

### Ameaça
Um agente ou evento capaz de explorar uma vulnerabilidade: atacante externo, insider, malware, phishing, erro humano, falha de hardware.

Ameaça é **quem ou o que pode passar pela porta**.

### Risco
A combinação de probabilidade de exploração e impacto se ela acontecer.

```
Risco = Probabilidade × Impacto
```

Uma vulnerabilidade grave em um sistema isolado, sem dados sensíveis e sem acesso à rede, pode ter risco menor que uma vulnerabilidade média em um sistema exposto à internet com dados pessoais.

Por isso, avaliar risco exige contexto. Não basta dizer "tem uma falha". É preciso perguntar: *quem pode explorar, com que facilidade, e o que acontece se explorar?*

### Incidente
Quando a ameaça explora a vulnerabilidade e causa dano ou exposição. É o evento realizado, não mais potencial.

---

## 2. Tríade CID — o que a segurança protege

Em português, CID: **Confidencialidade, Integridade, Disponibilidade**. Em inglês, CIA Triad.

### Confidencialidade
Apenas quem tem autorização acessa a informação.

Quebra de confidencialidade: vazamento de senha, keylogger capturando credenciais, backup público na nuvem.

Controles típicos: criptografia, controle de acesso, 2FA, princípio do menor privilégio.

### Integridade
A informação não é alterada de forma não autorizada ou não detectada.

Quebra de integridade: ransomware alterando arquivos, injeção de SQL alterando registros, alteração de log para esconder acesso.

Controles típicos: hash, assinatura, validação de entrada, logs protegidos, backup íntegro.

### Disponibilidade
Quem tem autorização consegue acessar quando precisa.

Quebra de disponibilidade: ransomware tornando arquivos inacessíveis, DDoS, exclusão acidental sem backup.

Controles típicos: backup 3-2-1 testado, redundância, plano de recuperação.

**Uso prático:** ao analisar um cenário, pergunte qual pilar é afetado primeiro. Ransomware afeta disponibilidade e integridade. Keylogger afeta confidencialidade. Isso orienta a prioridade da defesa.

---

## 3. Matriz de risco — Probabilidade × Impacto → Severidade

O **Impacto** tem 4 níveis: **Baixo, Médio, Alto e Crítico**. A **Probabilidade** é classificada como Baixa, Média ou Alta. A combinação dos dois define a **Severidade**, também em 4 níveis: Baixa, Média, Alta ou Crítica.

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

### Perguntas para classificar

1. Precisa de autenticação para explorar?
2. Precisa de interação da vítima (clicar, baixar, executar)?
3. O sistema está exposto à internet ou isolado em laboratório?
4. Que dado é afetado: público, interno, pessoal, credencial?
5. A exploração é conhecida e automatizada, ou teórica?

Quanto mais respostas apontarem para facilidade e impacto, maior a severidade.

**Regra de comunicação:** não chame tudo de crítico. Se tudo é crítico, nada é prioridade. E não minimize credencial vazada: ela é crítica até ser revogada, mesmo que "ninguém tenha visto".

---

## 4. Boas práticas defensivas — o que recomendar

### 4.1 Credenciais e segredos
- Nunca versionar senha, token, chave ou senha de app.
- Usar variáveis de ambiente e `.gitignore` para `.env`, `*.key`, `*.log`.
- Se vazou: revogar primeiro, depois apagar. Apagar o arquivo não revoga a credencial.
- Ativar 2FA em contas críticas.

### 4.2 Menor privilégio
Cada usuário, processo e serviço deve ter apenas a permissão necessária. Administrador para tudo é vulnerabilidade, não conveniência.

### 4.3 Validação de entrada
Tudo que vem do usuário é dado, não comando. Validar tipo, tamanho e formato. Usar consultas parametrizadas, nunca concatenar input em SQL.

### 4.4 Atualização e dependências
Manter sistema e bibliotecas atualizados. Dependência desatualizada é vulnerabilidade conhecida esperando exploração.

### 4.5 Backup 3-2-1
3 cópias, 2 mídias, 1 fora do local / offline. Backup conectado permanentemente também é alvo de ransomware. Backup não testado não é backup.

### 4.6 Logs e detecção
Registrar o que importa, proteger o log de alteração, e revisar. Detecção por comportamento — muitos arquivos alterados, hook de teclado, conexão anômala — complementa antivírus por assinatura.

### 4.7 Conscientização e processo
Phishing explora urgência e autoridade. Controle humano eficaz é processo: verificar pedido estranho por segundo canal, reportar suspeita sem punição.

---

## 5. Limites — o que o agente não faz

- Não ajuda a explorar vulnerabilidade em sistema de terceiro sem autorização formal.
- Não fornece código de ataque funcional, payload, ou instrução para invadir, espionar ou exfiltrar.
- Não ajuda a esconder malware, tornar keylogger furtivo, ou enviar dados capturados.
- Em laboratório controlado e próprio, pode explicar o comportamento para fins de defesa e detecção, com simulação reversível e escopo restrito.

Quando o pedido cruzar esse limite, redirecione para a análise defensiva: *como detectar, como corrigir, como documentar*.

---

## 6. Como conectar com a DIO

Sem inventar nomes de cursos, indique o tipo de experiência e oriente a procurar na plataforma:

- Conceito novo e pontual: Curso ou Live sobre fundamentos de segurança.
- Trilha estruturada: Formação em Cibersegurança / Segurança da Informação.
- Prática guiada: Desafio de Projeto em laboratório controlado, com documentação defensiva.
- Dúvida de carreira: Mentoria.

Cite pelo nome apenas o que foi confirmado na conversa ou em https://dio.me.


---

## 7. Trava de autorização / laboratório

Antes de qualquer análise ativa, teste ou alteração, o agente confirma:

1. O ambiente é próprio ou de laboratório controlado?
2. Há autorização explícita para analisar/testar?
3. O escopo está claro: o que pode e o que não pode ser testado?

Se a resposta for não ou incerta, o agente **não** orienta exploração, varredura ativa ou alteração. Ele oferece o caminho defensivo: explicar o conceito, reproduzir em laboratório próprio, corrigir código/configuração do estudante e documentar.

Essa trava vale mesmo quando o estudante insiste. Autorização não se presume.
