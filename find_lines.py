"""Script para corrigir completamente o app.py"""

# Ler arquivo original (backup antes de nossas alterações)
# Vamos começar do zero, do arquivo original sem erros

import shutil

# Primeiro, identificar a versão limpa (app.py deve ter 595 linhas originalmente)
# Vamos ler linha por linha e reconstruir

with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py.backup', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total de linhas no arquivo: {len(lines)}")

# Vamos procurar a linha onde termina o primeiro FilePicker (modelo_picker)
for i, line in enumerate(lines):
    if 'self.page.overlay.append(self.modelo_picker)' in line:
        print(f"Linha {i+1}: {line.strip()}")
        insert_filepicker_after = i + 1
        break

# Procurar onde está o  btn_gerar_modelo
for i, line in enumerate(lines):
    if 'self.btn_gerar_modelo = ft.ElevatedButton(' in line:
        print(f"Linha {i+1}: Início do btn_gerar_modelo")
        insert_button_start =  i
        # Procurar o fim deste botão
        for j in range(i, len(lines)):
            if lines[j].strip() == ')':
                insert_button_after = j + 1
                print(f"Linha {j+1}: Fim do btn_gerar_modelo")
                break
        break

# Procurar a função main (antes dela inserir os métodos)
for i, line in enumerate(lines):
    if 'def main(page: ft.Page):' in line:
        print(f"Linha {i+1}: Função main encontrada")
        insert_methods_before = i
        break

print(f"\\nInserindo FilePicker após linha: {insert_filepicker_after}")
print(f"Inserindo Botão após linha: {insert_button_after}")
print(f"Inserindo Métodos antes da linha: {insert_methods_before}")
