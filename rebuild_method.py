"""Script para reconstruir completamente o método _gerar_planilha_modelo_light"""

# Ler arquivo corrompido
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total de linhas: {len(lines)}")

# Encontrar início e fim do método corrompido
start_line = None
end_line = None

for i, line in enumerate(lines):
    if 'def _gerar_planilha_modelo_light(self, e):' in line:
        start_line = i
        print(f"Início do método na linha {i+1}")
    if start_line is not None and i > start_line and 'def _on_modelo_light_salvo(self, e:' in line:
        end_line = i
        print(f"Fim do método (início do próximo) na linha {i+1}")
        break

if start_line and end_line:
    # Remover método corrompido
    new_lines = lines[:start_line]
    
    # Adicionar método correto
    new_lines.append('    def _gerar_planilha_modelo_light(self, e):\r\n')
    new_lines.append('        """Gera planilha modelo Excel Light com apenas colunas obrigatórias."""\r\n')
    new_lines.append('        if not self.layout_selecionado:\r\n')
    new_lines.append('            self.page.snack_bar = ft.SnackBar(\r\n')
    new_lines.append('                content=ft.Text("Selecione um layout primeiro"),\r\n')
    new_lines.append('                bgcolor=ft.Colors.ORANGE_600\r\n')
    new_lines.append('            )\r\n')
    new_lines.append('            self.page.snack_bar.open = True\r\n')
    new_lines.append('            self.page.update()\r\n')
    new_lines.append('            return\r\n')
    new_lines.append('        \r\n')
    new_lines.append('        try:\r\n')
    new_lines.append('            from src.layouts import LAYOUTS_DISPONIVEIS\r\n')
    new_lines.append('            if self.layout_selecionado in LAYOUTS_DISPONIVEIS:\r\n')
    new_lines.append('                layout_class = LAYOUTS_DISPONIVEIS[self.layout_selecionado]["classe"]\r\n')
    new_lines.append('                \r\n')
    new_lines.append('                # Criar DataFrame temporário com todos os campos para instanciar\r\n')
    new_lines.append('                if hasattr(layout_class, "CAMPOS"):\r\n')
    new_lines.append('                    df_temp = pd.DataFrame(columns=layout_class.CAMPOS)\r\n')
    new_lines.append('                    layout_instance = layout_class(df_temp)\r\n')
    new_lines.append('                    \r\n')
    new_lines.append('                    # Pegar apenas campos obrigatórios + "layout"\r\n')
    new_lines.append('                    colunas = ["layout"] + layout_instance.colunas_obrigatorias\r\n')
    new_lines.append('                else:\r\n')
    new_lines.append('                    raise Exception("Layout não possui definição de campos")\r\n')
    new_lines.append('                \r\n')
    new_lines.append('                # Criar DataFrame vazio com apenas colunas obrigatórias\r\n')
    new_lines.append('                df_modelo_light = pd.DataFrame(columns=colunas)\r\n')
    new_lines.append('                \r\n')
    new_lines.append('                # Abrir diálogo para salvar\r\n')
    new_lines.append('                nome_arquivo = f"modelo_light_layout_{self.layout_selecionado}.xlsx"\r\n')
    new_lines.append('                self.modelo_light_picker.save_file(\r\n')
    new_lines.append('                    dialog_title="Salvar planilha modelo light",\r\n')
    new_lines.append('                    file_name=nome_arquivo,\r\n')
    new_lines.append('                    allowed_extensions=["xlsx"]\r\n')
    new_lines.append('                )\r\n')
    new_lines.append('                \r\n')
    new_lines.append('                # Armazenar temporariamente\r\n')
    new_lines.append('                self.df_modelo_light_temp = df_modelo_light\r\n')
    new_lines.append('                \r\n')
    new_lines.append('        except Exception as ex:\r\n')
    new_lines.append('            self.page.snack_bar = ft.SnackBar(\r\n')
    new_lines.append('                content=ft.Text(f"Erro ao gerar modelo light: {str(ex)}"),\r\n')
    new_lines.append('                bgcolor=ft.Colors.RED_600\r\n')
    new_lines.append('            )\r\n')
    new_lines.append('            self.page.snack_bar.open = True\r\n')
    new_lines.append('            self.page.update()\r\n')
    new_lines.append('    \r\n')
    
    # Adicionar resto do arquivo (a partir de _on_modelo_light_salvo)
    new_lines.extend(lines[end_line:])
    
    # Salvar
    with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    
    print(f"✅ Método reconstruído!")
    print(f"Total de linhas agora: {len(new_lines)}")
    
    # Verificar sintaxe
    try:
        with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
            code = f.read()
        compile(code, 'app.py', 'exec')
        print("✅ Sintaxe OK!")
    except SyntaxError as e:
        print(f"❌ Erro de sintaxe: {e}")
else:
    print("❌ Não encontrou os métodos")
