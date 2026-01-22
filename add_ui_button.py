"""Script para adicionar botão Light na UI"""

# Ler arquivo
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Substituir a seção do botão modelo para incluir ambos os botões em uma Row
old_button_section = '''                ft.Container(
                    content=self.btn_gerar_modelo,
                    margin=ft.margin.only(top=10)
                )'''

new_button_section = '''                ft.Row([
                    self.btn_gerar_modelo,
                    self.btn_gerar_modelo_light
                ], spacing=10, wrap=True)'''

# Fazer substituição
if old_button_section in content:
    content = content.replace(old_button_section, new_button_section)
    
    # Salvar arquivo
    with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ Botão Light adicionado na UI com sucesso!")
else:
    print("❌ Não foi possível encontrar a seção do botão para substituir")
    print("Procurando por:", repr(old_button_section[:50]))
