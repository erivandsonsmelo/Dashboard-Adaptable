# transform.py (Versão Robusta Baseada em Texto CSV)
import io
import os
import json
import pandas as pd
from google import genai
from google.genai import types

@staticmethod
def load_key():
    '''
    Carrega a chave da API do usuário.
    '''
    with open("./key.txt", "r", encoding="utf-8") as chave:
        chave_api = chave.read().strip()
    return chave_api



def higienizar_com_gemini(caminho_arquivo_sujo):
    """
    Lê uma planilha suja, envia para o Gemini limpar, recebe o resultado
    em formato CSV textual encapsulado em um JSON estável e reconverte para DataFrame.
    """
    client = genai.Client(api_key=load_key())

    print(f"\n[AI] Lendo arquivo bruto: {caminho_arquivo_sujo}")
    df_sujo = pd.read_csv(caminho_arquivo_sujo)
    conteudo_planilha_texto = df_sujo.to_string(index=False)

    # 1. Prompt focado em gerar uma saída CSV textual limpa
    prompt = f"""
    Você é um Engenheiro de Dados especialista em Higienização de Planilhas.
    Analise a tabela textual abaixo e aplique as seguintes regras de limpeza:
    1. Remova linhas duplicadas ou registros repetidos.
    2. Padronize os textos das células deixando no padrão de título (Ex: 'camiseta algodão' ou 'CAMISETA' vira 'Camiseta Algodão').
    3. Remova símbolos de moeda (como R$) e espaços extras que estejam grudados nos números.
    4. Trate dados vazios ou nulos de forma coerente (Texto em branco vira 'Não Informado', números vazios viram 0).

    Gere como resultado final uma string contendo a planilha inteira limpa formatada estritamente como um CSV válido (usando vírgulas como separador e mantendo os cabeçalhos originais).

    Dados da Planilha Suja:
    {conteudo_planilha_texto}
    """

    print("[AI] Enviando dados para o modelo gemini-2.5-flash...")

    # 2. Schema fixo e estável: o Gemini SEMPRE retornará um objeto com a chave "csv_limpo"
    resposta = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "csv_limpo": {
                        "type": "STRING",
                        "description": "A planilha inteira limpa e higienizada, formatada estritamente como texto CSV."
                    }
                },
                "required": ["csv_limpo"]
            }
        ),
    )

    # 3. Processar a resposta estruturada
    try:
        resposta_json = json.loads(resposta.text.strip())
        csv_texto = resposta_json["csv_limpo"]
        
        # O io.StringIO faz o Python tratar a string de texto do Gemini como se fosse um arquivo aberto
        df_limpo = pd.read_csv(io.StringIO(csv_texto))
        
        # Remove espaços que possam ter ficado nos nomes das colunas
        df_limpo.columns = df_limpo.columns.str.strip()

        print("\n--- Dados Higienizados pela IA ---")
        print(df_limpo)
        
        if not df_limpo.empty:
            os.makedirs("dados_limpos", exist_ok=True)
            caminho_salvamento = os.path.join("dados_limpos", "dados_higienizados.csv")
            df_limpo.to_csv(caminho_salvamento, index=False)
            print(f"\n[Sucesso] Arquivo salvo pronto para o dashboard em: {caminho_salvamento}")
            return caminho_salvamento
        else:
            print("\n[Erro] O Gemini gerou um CSV textual sem dados.")
            return None

    except Exception as e:
        print(f"Erro ao processar e converter o CSV textual: {e}")
        print("Resposta original do modelo:", resposta.text)
        return None

if __name__ == "__main__":
    # Testando com o nosso arquivo de vendas bagunçado
    arquivo_teste = os.path.join("dados_brutos", "vendas_loja.csv")
    higienizar_com_gemini(arquivo_teste)