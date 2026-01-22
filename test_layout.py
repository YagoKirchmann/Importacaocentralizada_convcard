# -*- coding: utf-8 -*-
"""Script para testar se o método está funcionando"""

# Testar se conseguimos instanciar o layout e pegar colunas obrigatórias
import pandas as pd
from src.layouts import LAYOUTS_DISPONIVEIS

layout_selecionado = "10"

try:
    print(f"Testando Layout {layout_selecionado}...")
    
    if layout_selecionado in LAYOUTS_DISPONIVEIS:
        layout_class = LAYOUTS_DISPONIVEIS[layout_selecionado]["classe"]
        print(f"✓ Classe encontrada: {layout_class}")
        
        # Criar instância temporária
        cols = getattr(layout_class, "CAMPOS", [])
        df_temp = pd.DataFrame(columns=cols)
        layout_instance = layout_class(df_temp)
        print(f"✓ Instância criada")
        
        # Tentar acessar colunas_obrigatorias
        if hasattr(layout_instance, 'colunas_obrigatorias'):
            colunas_obrig = layout_instance.colunas_obrigatorias
            print(f"✓ Colunas obrigatórias: {colunas_obrig}")
            print(f"✓ Total: {len(colunas_obrig)} campos")
            
            # Criar lista com layout
            colunas = ["layout"] + colunas_obrig
            print(f"✓ Colunas finais (com 'layout'): {colunas}")
            print(f"✓ Total final: {len(colunas)} campos")
            
            # Criar DataFrame
            df_modelo = pd.DataFrame(columns=colunas)
            print(f"✓ DataFrame criado com {len(df_modelo.columns)} colunas")
            print("✅ TUDO FUNCIONOU!")
        else:
            print("❌ Layout não tem propriedade 'colunas_obrigatorias'")
    else:
        print(f"❌ Layout {layout_selecionado} não encontrado em LAYOUTS_DISPONIVEIS")
        print(f"Layouts disponíveis: {list(LAYOUTS_DISPONIVEIS.keys())}")
        
except Exception as ex:
    print(f"❌ Erro: {ex}")
    import traceback
    traceback.print_exc()
