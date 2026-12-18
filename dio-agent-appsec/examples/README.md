# Exemplo: `app.py` — antes e depois

Código próprio, de laboratório, usado para testar a skill `vulnerability-analysis`. O arquivo `examples/app.py` contém a versão corrigida.

## Antes — entrada concatenada na query

```python
cursor.execute(
    f"SELECT 1 FROM users WHERE username = '{user}' AND password = '{password}'"
)
```

## Depois — query parametrizada, em `examples/app.py`

```python
cursor.execute(
    "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
    (user, password),
)
```

## Análise no formato fixo da skill

| Campo | Análise |
|---|---|
| **Causa** | Na versão anterior, a entrada do usuário era concatenada na query e passava a ser interpretada como comando SQL, causa raiz de SQL Injection; na versão corrigida, a query parametrizada faz o banco tratar a entrada sempre como dado |
| **Pilar CID afetado** | Confidencialidade, pelo risco de bypass de login e vazamento; Integridade, pelo risco de alteração de registros via injeção |
| **Impacto** | Alto, por afetar autenticação e dados de usuários |
| **Probabilidade** | Alta se o login estiver exposto, por ser técnica conhecida e sem exigir autenticação prévia |
| **Severidade** | Crítica na versão anterior exposta, conforme a matriz de `agent/knowledge/security-basics.md`; risco eliminado para SQL Injection na versão parametrizada |

Verificação em laboratório: login legítimo continua funcionando e entradas com caracteres de injeção não concedem acesso indevido.

Limite do exemplo: o foco é SQL Injection. Em sistema real, senha exige hash com algoritmo apropriado e 2FA, temas de estudo seguintes.
