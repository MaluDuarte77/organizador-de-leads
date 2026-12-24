"""
Organizador de Leads
--------------------
Projeto de estudos da Maria Luiza (Malu), feito depois do curso
"Automações e assistentes de desenvolvimento" (Santander Open Academy).

O que ele faz, em linguagem simples:
Imagine uma gaveta cheia de papéis com nomes de clientes: alguns repetidos,
uns sem e-mail, outros com o telefone escrito de qualquer jeito.
Este programa arruma a gaveta:
  1. Lê uma planilha CSV de contatos (nome, email, telefone, empresa)
  2. Limpa os espaços sobrando e padroniza o e-mail (tudo minúsculo)
  3. Remove contatos duplicados (mesmo e-mail)
  4. Separa quem está sem e-mail ou sem telefone
  5. Gera uma planilha nova, limpinha: leads_organizados.csv
  6. Mostra um resuminho no final

Como rodar:
    python organizador_leads.py
(usa o arquivo leads_exemplo.csv que vem junto)
"""

import csv


def limpar_texto(valor):
    """Tira espaços sobrando do começo e do fim. Se vier vazio, devolve ''."""
    if valor is None:
        return ""
    return valor.strip()


def organizar_leads(arquivo_entrada, arquivo_saida):
    leads_organizados = []
    emails_vistos = set()  # guarda os e-mails que já entraram, pra barrar duplicado
    total_lidos = 0
    duplicados = 0
    sem_email = 0
    sem_telefone = 0

    with open(arquivo_entrada, newline="", encoding="utf-8") as entrada:
        leitor = csv.DictReader(entrada)

        for linha in leitor:
            total_lidos += 1

            nome = limpar_texto(linha.get("nome"))
            email = limpar_texto(linha.get("email")).lower()
            telefone = limpar_texto(linha.get("telefone"))
            empresa = limpar_texto(linha.get("empresa"))

            # Sem e-mail não dá pra identificar o lead: conta e pula
            if not email:
                sem_email += 1
                continue

            # E-mail repetido = lead duplicado: conta e pula
            if email in emails_vistos:
                duplicados += 1
                continue

            emails_vistos.add(email)

            if not telefone:
                sem_telefone += 1

            leads_organizados.append(
                {
                    "nome": nome,
                    "email": email,
                    "telefone": telefone,
                    "empresa": empresa,
                }
            )

    # Ordena por nome, pra planilha final ficar fácil de ler
    leads_organizados.sort(key=lambda lead: lead["nome"].lower())

    with open(arquivo_saida, "w", newline="", encoding="utf-8") as saida:
        escritor = csv.DictWriter(
            saida, fieldnames=["nome", "email", "telefone", "empresa"]
        )
        escritor.writeheader()
        escritor.writerows(leads_organizados)

    print("=== Resumo da organização ===")
    print(f"Contatos lidos:        {total_lidos}")
    print(f"Leads organizados:     {len(leads_organizados)}")
    print(f"Duplicados removidos:  {duplicados}")
    print(f"Sem e-mail (pulados):  {sem_email}")
    print(f"Sem telefone:          {sem_telefone}")
    print(f"Planilha gerada:       {arquivo_saida}")


if __name__ == "__main__":
    organizar_leads("leads_exemplo.csv", "leads_organizados.csv")
