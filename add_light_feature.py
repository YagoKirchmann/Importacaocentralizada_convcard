"""Script para adicionar funcionalidade Light Template ao app.py"""
import sys

# Ler arquivo original
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 1. Adicionar FilePicker após linha 103
filepicker_code = [
    '        \r\n',
    '        # FilePicker para salvar planilha modelo light (apenas campos obrigatórios)\r\n',
    '        self.modelo_light_picker = ft.FilePicker(\r\n',
    '            on_result=self._on_modelo_light_salvo\r\n',
    '        )\r\n',
    '        self.page.overlay.append(self.modelo_light_picker)\r\n',
]

# 2. Adicionar botão após linha 137 (+ 6 linhas do FilePicker = 143)
button_code = [
    '        \r\n',
    '        # Botão para gerar planilha modelo light (apenas campos obrigatórios)\r\n',
    '        self.btn_gerar_modelo_light = ft.ElevatedButton(\r\n',
    '            text="Gerar Planilha Modelo Light",\r\n',
    '            icon=ft.Icons.DESCRIPTION_OUTLINED,\r\n',
    '            on_click=self._gerar_planilha_modelo_light,\r\n',
    '            style=ft.ButtonStyle(\r\n',
    '                bgcolor=ft.Colors.TEAL_600,\r\n',
    '                color=ft.Colors.WHITE\r\n',
    '            )\r\n',
    '        )\r\n',
]

# 3. Adicionar métodos antes da função main (linha 609 - 6 linhas antes = linha 608 original + 17 do botão= 625)
light_methods = [
    '    \r\n',
    '    def _gerar_planilha_modelo_light(self, e):\r\n',
    '        """Gera planilha modelo Excel Light com apenas colunas obrigatórias."""\r\n',
    '        if not self.layout_selecionado:\r\n',
    '            self.page.snack_bar = ft.SnackBar(\r\n',
    '                content=ft.Text("Selecione um layout primeiro"),\r\n',
    '                bgcolor=ft.Colors.ORANGE_600\r\n',
    '            )\r\n',
    '            self.page.snack_bar.open = True\r\n',
    '            self.page.update()\r\n',
    '            return\r\n',
    '        \r\n',
    '        try:\r\n',
    '            # Obter layout\r\n',
    '            from src.layouts import LAYOUTS_DISPONIVEIS\r\n',
    '            if self.layout_selecionado in LAYOUTS_DISPONIVEIS:\r\n',
    '                layout_class = LAYOUTS_DISPONIVEIS[self.layout_selecionado]["classe"]\r\n',
    '                \r\n',
    '                # Criar instância temporária para acessar colunas_obrigatorias\r\n',
    '                import pandas as pd\r\n',
    '                df_temp = pd.DataFrame()\r\n',
    '                layout_instance = layout_class(df_temp)\r\n',
    '                \r\n',
    '                # Pegar apenas campos obrigatórios + campo "layout"\r\n',
    '                colunas = ["layout"] + layout_instance.colunas_obrigatorias\r\n',
    '                \r\n',
    '                # Criar DataFrame vazio com apenas as colunas obrigatórias\r\n',
    '                df_modelo_light = pd.DataFrame(columns=colunas)\r\n',
    '                \r\n',
    '                # Abrir diálogo para salvar\r\n',
    '                nome_arquivo = f"modelo_light_layout_{self.layout_selecionado}.xlsx"\r\n',
    '                self.modelo_light_picker.save_file(\r\n',
    '                    dialog_title="Salvar planilha modelo light",\r\n',
    '                    file_name=nome_arquivo,\r\n',
    '                    allowed_extensions=["xlsx"]\r\n',
    '                )\r\n',
    '                \r\n',
    '                # Armazenar temporariamente\r\n',
    '                self.df_modelo_light_temp = df_modelo_light\r\n',
    '                \r\n',
    '        except Exception as ex:\r\n',
    '            self.page.snack_bar = ft.SnackBar(\r\n',
    '                content=ft.Text(f"Erro ao gerar modelo light: {str(ex)}"),\r\n',
    '                bgcolor=ft.Colors.RED_600\r\n',
    '            )\r\n',
    '            self.page.snack_bar.open = True\r\n',
    '            self.page.update()\r\n',
    '    \r\n',
    '    def _on_modelo_light_salvo(self, e: ft.FilePickerResultEvent):\r\n',
    '        """Callback quando usuário escolhe onde salvar planilha modelo light."""\r\n',  
    '        if e.path and hasattr(self, "df_modelo_light_temp"):\r\n',
    '            try:\r\n',
    '                # Salvar Excel\r\n',
    '                self.df_modelo_light_temp.to_excel(e.path, index=False, engine="openpyxl")\r\n',
    '                \r\n',
    '                self._log(f"✅ Planilha modelo light gerada!")\r\n',
    '                self._log(f"   └─ Caminho: {e.path}")\r\n',
    '                self._log(f"   └─ Colunas (apenas obrigatórias): {len(self.df_modelo_light_temp.columns)}")\r\n',
    '                \r\n',
    '                self.page.snack_bar = ft.SnackBar(\r\n',
    '                    content=ft.Text(f"Planilha modelo light salva: {os.path.basename(e.path)}"),\r\n',
    '                    bgcolor=ft.Colors.GREEN_600\r\n',
    '                )\r\n',
    '                self.page.snack_bar.open = True\r\n',
    '                \r\n',
    '                # Limpar temp\r\n',
    '                delattr(self, "df_modelo_light_temp")\r\n',
    '                \r\n',
    '            except Exception as ex:\r\n',
    '                self.page.snack_bar = ft.SnackBar(\r\n',
    '                    content=ft.Text(f"Erro ao salvar: {str(ex)}"),\r\n',
    '                    bgcolor=ft.Colors.RED_600\r\n',
    '                )\r\n',
    '                self.page.snack_bar.open = True\r\n',
    '        \r\n',
    '        self.page.update()\r\n',
]

# Construir novo arquivo
new_lines = (
    lines[:103] + filepicker_code +  # Adicionar FilePicker
    lines[103:137+6] + button_code +  # Adicionar botão (137 original + 6 do filepicker)
    lines[137+6:589+6+11] + light_methods +  # Adicionar métodos antes da função main
    lines[589+6+11:]  # Resto do arquivo
)

# Salvar arquivo modificado
with open(r'c:\Users\manutencao\Downloads\Layouts\src\ui\app.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("✅ Arquivo modificado com sucesso!")
print(f"   - FilePicker adicionado na linha 104")
print(f"   - Botão adicionado após linha {137+6}")
print(f"   - Métodos adicionados antes da função main")
