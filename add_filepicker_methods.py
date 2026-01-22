"""Script para adicionar FilePicker e métodos callback"""

# Ler arquivo
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total de linhas: {len(lines)}")

# 1. Adicionar FilePicker após self.page.overlay.append(self.modelo_picker)
for i, line in enumerate(lines):
    if 'self.page.overlay.append(self.modelo_picker)' in line:
        print(f"Encontrado modelo_picker na linha {i+1}")
        insert_filepicker_at = i + 1
        break

# 2. Encontrar onde adicionar os métodos (antes de def main)
for i, line in enumerate(lines):
    if 'def main(page: ft.Page):' in line:
        print(f"Encontrado main na linha {i+1}")
        insert_methods_at = i
        break

# Construir novo arquivo
new_lines = []

# Parte 1: Até o FilePicker
new_lines.extend(lines[:insert_filepicker_at])

# Adicionar FilePicker light
new_lines.append('        \r\n')
new_lines.append('        # FilePicker para salvar planilha modelo light\r\n')
new_lines.append('        self.modelo_light_picker = ft.FilePicker(\r\n')
new_lines.append('            on_result=self._on_modelo_light_salvo\r\n')
new_lines.append('        )\r\n')
new_lines.append('        self.page.overlay.append(self.modelo_light_picker)\r\n')

# Parte 2: Do FilePicker até antes do main
new_lines.extend(lines[insert_filepicker_at:insert_methods_at])

# Adicionar métodos callback
new_lines.append('    \r\n')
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
new_lines.append('                # Criar instância temporária para acessar colunas_obrigatorias\r\n')
new_lines.append('                df_temp = pd.DataFrame()\r\n')
new_lines.append('                layout_instance = layout_class(df_temp)\r\n')
new_lines.append('                \r\n')
new_lines.append('                # Pegar apenas campos obrigatórios + "layout"\r\n')
new_lines.append('                colunas = ["layout"] + layout_instance.colunas_obrigatorias\r\n')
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
new_lines.append('    def _on_modelo_light_salvo(self, e: ft.FilePickerResultEvent):\r\n')
new_lines.append('        """Callback quando usuário escolhe onde salvar planilha modelo light."""\r\n')
new_lines.append('        if e.path and hasattr(self, "df_modelo_light_temp"):\r\n')
new_lines.append('            try:\r\n')
new_lines.append('                # Salvar Excel\r\n')
new_lines.append('                self.df_modelo_light_temp.to_excel(e.path, index=False, engine="openpyxl")\r\n')
new_lines.append('                \r\n')
new_lines.append('                self._log(f"✅ Planilha modelo light gerada!")\r\n')
new_lines.append('                self._log(f"   └─ Caminho: {e.path}")\r\n')
new_lines.append('                self._log(f"   └─ Colunas (apenas obrigatórias): {len(self.df_modelo_light_temp.columns)}")\r\n')
new_lines.append('                \r\n')
new_lines.append('                self.page.snack_bar = ft.SnackBar(\r\n')
new_lines.append('                    content=ft.Text(f"Planilha modelo light salva: {os.path.basename(e.path)}"),\r\n')
new_lines.append('                    bgcolor=ft.Colors.GREEN_600\r\n')
new_lines.append('                )\r\n')
new_lines.append('                self.page.snack_bar.open = True\r\n')
new_lines.append('                \r\n')
new_lines.append('                # Limpar temp\r\n')
new_lines.append('                delattr(self, "df_modelo_light_temp")\r\n')
new_lines.append('                \r\n')
new_lines.append('            except Exception as ex:\r\n')
new_lines.append('                self.page.snack_bar = ft.SnackBar(\r\n')
new_lines.append('                    content=ft.Text(f"Erro ao salvar: {str(ex)}"),\r\n')
new_lines.append('                    bgcolor=ft.Colors.RED_600\r\n')
new_lines.append('                )\r\n')
new_lines.append('                self.page.snack_bar.open = True\r\n')
new_lines.append('        \r\n')
new_lines.append('        self.page.update()\r\n')
new_lines.append('\r\n')

# Parte 3: Função main e resto
new_lines.extend(lines[insert_methods_at:])

print(f"Total de linhas após adicionar: {len(new_lines)}")

# Salvar
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

# Verificar sintaxe
try:
    with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
        code = f.read()
    compile(code, 'app.py', 'exec')
    print("✅ FilePicker e métodos adicionados com sucesso!")
    print("✅ Sintaxe OK!")
except SyntaxError as e:
    print(f"❌ Erro de sintaxe: {e}")
