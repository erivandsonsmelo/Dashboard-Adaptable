# app.py
import streamlit as st
import pandas as pd
import os
from transform import higienizar_com_gemini

# Configuração inicial da página web de acordo com os padrões atuais
st.set_page_config(page_title="Higienizador com IA", layout="wide")

st.title("🧙‍♂️ Higienizador Universal de Dados & Dashboard")

# Componente de upload de arquivo
arquivo_enviado = st.file_uploader("Escolha sua planilha suja (Formato CSV)", type=["csv"])

if arquivo_enviado is not None:
    os.makedirs("dados_brutos", exist_ok=True)
    caminho_temporario = os.path.join("dados_brutos", "temp_upload.csv")
    
    with open(caminho_temporario, "wb") as f:
        f.write(arquivo_enviado.getbuffer())
        
    st.success("🎉 Arquivo carregado com sucesso!")
    
    try:
        # Tenta ler de forma flexível substituindo ou pulando erros de tokenização
        df_original = pd.read_csv(caminho_temporario, sep=',', engine='python', on_bad_lines='skip')
        st.markdown("### 👀 Dados Originais Enviados (Amostra)")
        st.dataframe(df_original, width='stretch')

        if st.button("✨ Higienizar Planilha com IA"):
            with st.spinner("O Gemini está processando sua planilha..."):
                caminho_limpo = higienizar_com_gemini(caminho_temporario)
                
                if caminho_limpo and os.path.exists(caminho_limpo):
                    st.balloons()
                    df_limpo = pd.read_csv(caminho_limpo)
                    
                    st.markdown("### 🧼 Resultado da Higienização")
                    st.dataframe(df_limpo, width='stretch')
                    
                    st.markdown("### 📈 Visualização Automática")
                    
                    # CORREÇÃO: Filtro explícito adaptado para compatibilidade com Pandas 3+
                    colunas_numericas = df_limpo.select_dtypes(include=['float64', 'int64']).columns.tolist()
                    colunas_texto = df_limpo.select_dtypes(include=['object', 'string']).columns.tolist()
                    
                    if colunas_numericas and colunas_texto:
                        st.bar_chart(data=df_limpo, x=colunas_texto[0], y=colunas_numericas[0])
                else:
                    st.error("Erro no processamento. Olhe o terminal para ver o erro.")
                    
    except Exception as e:
        st.error(f"Erro ao ler o arquivo CSV original: {e}")