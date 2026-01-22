"""Testar acesso direto às colunas obrigatórias"""

from src.layouts import LAYOUTS_DISPONIVEIS

layout_selecionado = "07"

if layout_selecionado in LAYOUTS_DISPONIVEIS:
    layout_class = LAYOUTS_DISPONIVEIS[layout_selecionado]["classe"]
    
    # Tentar acessar como atributo de classe
    print(f"Classe: {layout_class}")
    print(f"Possui CAMPOS? {hasattr(layout_class, 'CAMPOS')}")
    print(f"Possui colunas_obrigatorias? {hasattr(layout_class, 'colunas_obrigatorias')}")
    
    # Verificar se é property
    import inspect
    for name, obj in inspect.getmembers(layout_class):
        if name == 'colunas_obrigatorias':
            print(f"colunas_obrigatorias é: {type(obj)}")
            print(f"É property? {isinstance(obj, property)}")
    
    # Tentar criar instância com DataFrame que tem as colunas necessárias
    import pandas as pd
    
    # Criar DataFrame com as colunas obrigatórias fictícias
    df_fake = pd.DataFrame(columns=[
        "cod_rede", "identificacaoConveniada", "identificadorChaveTitular",
        "valorChaveTitular", "nom_func", "num_cpf", "dat_nascto", "chaveParaBusca"
    ])
    
    try:
        instance = layout_class(df_fake)
        print(f"✓ Instância criada com sucesso")
        print(f"Colunas obrigatórias: {instance.colunas_obrigatorias}")
    except Exception as e:
        print(f"❌ Erro ao criar instância: {e}")
