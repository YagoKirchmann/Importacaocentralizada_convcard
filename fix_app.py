"""Script para corrigir o app.py removendo as linhas duplicadas/erradas"""

# Ler o arquivo corrompido
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Encontrar e corrigir a seção do botão gerar_modelo (linhas 153-184)
# Vamos remover as linhas erradas (156-177) e reconstruir corretamente

print("Corrigindo app.py...")
print(f"Total de linhas antes: {len(lines)}")

# Criar nova lista de linhas
new_lines = []

# Copiar até linha 155 (inclusive)
new_lines.extend(lines[:155])

# Adicionar resto do btn_gerar_modelo corretamente
new_lines.append('            icon=ft.Icons.DESCRIPTION,\r\n')
new_lines.append('            on_click=self._gerar_planilha_modelo,\r\n')
new_lines.append('            style=ft.ButtonStyle(\r\n')
new_lines.append('                bgcolor=ft.Colors.PURPLE_600,\r\n')
new_lines.append('                color=ft.Colors.WHITE\r\n')
new_lines.append('            )\r\n')
new_lines.append('        )\r\n')
new_lines.append('        \r\n')

# Adicionar btn_gerar_modelo_light
new_lines.append('        # Botão para gerar planilha modelo light (apenas campos obrigatórios)\r\n')
new_lines.append('        self.btn_gerar_modelo_light = ft.ElevatedButton(\r\n')
new_lines.append('            text="Gerar Planilha Modelo Light",\r\n')
new_lines.append('            icon=ft.Icons.DESCRIPTION_OUTLINED,\r\n')
new_lines.append('            on_click=self._gerar_planilha_modelo_light,\r\n')
new_lines.append('            style=ft.ButtonStyle(\r\n')
new_lines.append('                bgcolor=ft.Colors.TEAL_600,\r\n')
new_lines.append('                color=ft.Colors.WHITE\r\n')
new_lines.append('            )\r\n')
new_lines.append('        )\r\n')
new_lines.append('        \r\n')

# Pular as linhas corrompidas (156-184) e continuar do resto
# Linhas 178-184 têm o resto do btn_gerar_modelo que já adicionamos
new_lines.extend(lines[185:])  # Continuar do Dropdown de layouts

print(f"Total de linhas depois: {len(new_lines)}")

# Salvar arquivo corrigido
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("✅ Arquivo corrigido!")
print("Verificando se não há erros de sintaxe...")

# Tentar compilar para verificar sintaxe
try:
    with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
        code = f.read()
    compile(code, 'app.py', 'exec')
    print("✅ Sintaxe OK!")
except SyntaxError as e:
    print(f"❌ Ainda há erro de sintaxe: {e}")
