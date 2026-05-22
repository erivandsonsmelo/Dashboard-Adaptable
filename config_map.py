# config_map.py

CONFIGURACOES = {
    "vendas": {
        "colunas_obrigatorias": ["item_nome", "valor_numerico", "quantidade"],
        "mapeamento_colunas": {
            # "Nome que vem na planilha": "Nome padronizado interno"
            "produto": "item_nome",
            "Item": "item_nome",
            "preco_unitario": "valor_numerico",
            "Valor": "valor_numerico",
            "quantidade": "quantidade",
            "Qtd": "quantidade"
        },
        "remover_cifrao": ["valor_numerico"]
    },
    
    "testes_qa": {
        "colunas_obrigatorias": ["caso_teste", "status", "duracao_segundos"],
        "mapeamento_colunas": {
            "Nome do Caso de Teste": "caso_teste",
            "test_name": "caso_teste",
            "Status_Run": "status",
            "resultado": "status",
            "Tempo_ms": "duracao_segundos",
            "duration": "duracao_segundos"
        },
        "dividir_por_mil": ["duracao_segundos"] # Converte milissegundos para segundos
    }
}