# Organizador de Leads 🗂️

Projeto de estudos feito depois do curso **"Automações e assistentes de desenvolvimento"** (Santander Open Academy).

Trabalho como Assistente de Vendas e curso Engenharia de Software. Este projeto une os dois lados: automatizar uma tarefa chata e repetitiva da área comercial — organizar uma lista de leads bagunçada.

## O problema

Listas de contatos chegam bagunçadas: nomes repetidos, e-mails com letras maiúsculas e espaços sobrando, contatos sem e-mail. Organizar isso na mão toma tempo e dá erro.

## O que o programa faz

1. Lê uma planilha CSV de contatos (`nome, email, telefone, empresa`)
2. Limpa espaços sobrando e padroniza os e-mails (tudo minúsculo)
3. Remove contatos duplicados (mesmo e-mail)
4. Pula contatos sem e-mail e conta quantos ficaram sem telefone
5. Gera uma planilha nova e limpa: `leads_organizados.csv`, ordenada por nome
6. Mostra um resumo do que foi feito

## Como rodar

```bash
python organizador_leads.py
```

Ele usa o arquivo `leads_exemplo.csv` (dados fictícios de exemplo) e gera o `leads_organizados.csv`.

Saída esperada com o exemplo:

```
=== Resumo da organização ===
Contatos lidos:        7
Leads organizados:     4
Duplicados removidos:  2
Sem e-mail (pulados):  1
Sem telefone:          1
Planilha gerada:       leads_organizados.csv
```

## O que aprendi

- Ler e escrever arquivos CSV com o módulo `csv` do Python
- Usar `set` para detectar duplicados de forma simples
- Limpar e padronizar dados antes de usar (`strip()`, `lower()`)
- Pensar em automação a partir de um problema real da área comercial

## Próximos passos

- [ ] Validar formato de e-mail e telefone
- [ ] Aceitar planilhas `.xlsx` (Excel)
- [ ] Integrar com uma ferramenta de automação (n8n) e CRM (HubSpot)
