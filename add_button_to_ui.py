"""Script para adicionar botão light na UI"""

# Ler arquivo
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Procurar e substituir a seção de configuração
old_config = '''                ft.Container(
                    content=self.btn_gerar_modelo,
                    margin=ft.margin.only(top=10)
                )'''

new_config = '''                ft.Row([
                    self.btn_gerar_modelo,
                    self.btn_gerar_modelo_light
                ], spacing=10, wrap=True)'''

if old_config in content:
    content = content.replace(old_config, new_config)
    
    # Salvar
    with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Verificar sintaxe
    try:
        compile(content, 'app.py', 'exec')
        print("✅ Botão Light adicionado à UI com sucesso!")
        print("✅ Sintaxe OK - pronto para executar!")
    except SyntaxError as e:
        print(f"❌ Erro de sintaxe: {e}")
else:
    print("❌ Não encontrou a seção para substituir")
    # Vamos procurar manualmente
    if 'ft.Container(' in content and 'self.btn_gerar_modelo,' in content:
        print("Encontrado ft.Container e btn_gerar_modelo")
