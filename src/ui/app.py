"""
Interface gráfica do aplicativo ETL usando Flet.
"""

import os
import flet as ft
import pandas as pd
from typing import Optional

# Imports do projeto
from src.services.file_reader import FileReader
from src.services.file_writer import FileWriter
from src.layouts import obter_layout, listar_layouts


class ETLApp:
    """
    Aplicação principal do conversor ETL.
    """
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.arquivo_selecionado: Optional[str] = None
        self.layout_selecionado: Optional[str] = None
        self.formato_saida: str = "TXT"
        
        # Caminho base do projeto
        self.base_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        self._configurar_pagina()
        self._criar_componentes()
        self._construir_ui()
    
    def _configurar_pagina(self):
        """Configura propriedades da página."""
        self.page.title = "Importação Centralizada - Convcard"
        self.page.window.width = 700
        self.page.window.height = 700
        self.page.window.resizable = True
        self.page.padding = 20
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.scroll = ft.ScrollMode.AUTO
        
        # Define o ícone da janela (formato ICO para Windows)
        icone_path = os.path.join(self.base_path, "icon.ico")
        if os.path.exists(icone_path):
            self.page.window.icon = icone_path
    
    def _alternar_tema(self, e):
        """Alterna entre modo claro e escuro."""
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
            self.page.theme = ft.Theme(
                color_scheme=ft.ColorScheme(
                    background="#1e1e2e",
                    surface="#313244",
                    primary=ft.Colors.BLUE_400,
                )
            )
            self.btn_tema.icon = ft.Icons.LIGHT_MODE
            self.btn_tema.tooltip = "Modo Claro"
            # Troca logo para versão escura
            logo_escuro = os.path.join(self.base_path, "Logos - Convcard-22.png")
            if os.path.exists(logo_escuro):
                self.logo_widget.src = logo_escuro
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
            self.page.theme = ft.Theme()
            self.btn_tema.icon = ft.Icons.DARK_MODE
            self.btn_tema.tooltip = "Modo Escuro"
            # Volta logo para versão clara
            logo_claro = os.path.join(self.base_path, "Logos - Convcard-12.png")
            if os.path.exists(logo_claro):
                self.logo_widget.src = logo_claro
        self.page.update()
    
    def _criar_componentes(self):
        """Cria todos os componentes da interface."""
        
        # Botão para alternar tema
        self.btn_tema = ft.IconButton(
            icon=ft.Icons.DARK_MODE,
            tooltip="Modo Escuro",
            on_click=self._alternar_tema
        )
        
        # FilePicker para seleção de arquivo de entrada
        self.file_picker = ft.FilePicker(
            on_result=self._on_arquivo_selecionado
        )
        self.page.overlay.append(self.file_picker)
        
        # FilePicker para salvar arquivo de saída
        self.save_picker = ft.FilePicker(
            on_result=self._on_local_salvar_selecionado
        )
        self.page.overlay.append(self.save_picker)
        
        # FilePicker para salvar planilha modelo
        self.modelo_picker = ft.FilePicker(
            on_result=self._on_modelo_salvo
        )
        self.page.overlay.append(self.modelo_picker)
        

        # FilePicker para salvar planilha modelo light

        self.modelo_light_picker = ft.FilePicker(

            on_result=self._on_modelo_light_salvo

        )

        self.page.overlay.append(self.modelo_light_picker)

        

        # FilePicker para salvar planilha modelo light (apenas campos obrigatórios)

        self.modelo_light_picker = ft.FilePicker(

            on_result=self._on_modelo_light_salvo

        )

        self.page.overlay.append(self.modelo_light_picker)

        

        # FilePicker para salvar planilha modelo light (apenas campos obrigatórios)

        self.modelo_light_picker = ft.FilePicker(

            on_result=self._on_modelo_light_salvo

        )

        self.page.overlay.append(self.modelo_light_picker)

        
        # Variáveis para armazenar dados processados temporariamente
        self.dados_processados = None
        self.conteudo_processado = None
        
        # Campo de texto mostrando arquivo selecionado
        self.txt_arquivo = ft.TextField(
            label="Arquivo de entrada",
            hint_text="Clique em 'Selecionar Arquivo' para escolher",
            read_only=True,
            expand=True,
            border_color=ft.Colors.BLUE_400
        )
        
        # Botão para selecionar arquivo
        self.btn_selecionar = ft.ElevatedButton(
            text="Selecionar Arquivo",
            icon=ft.Icons.FOLDER_OPEN,
            on_click=self._abrir_file_picker,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.BLUE_600,
                color=ft.Colors.WHITE
            )
        )
        
        # Botão para gerar planilha modelo
        self.btn_gerar_modelo = ft.ElevatedButton(
            text="Gerar Planilha Modelo",
            icon=ft.Icons.DESCRIPTION,

            on_click=self._gerar_planilha_modelo,

            style=ft.ButtonStyle(

                bgcolor=ft.Colors.PURPLE_600,

                color=ft.Colors.WHITE

            )

        )

        

        # Botão para gerar planilha modelo light (apenas campos obrigatórios)

        self.btn_gerar_modelo_light = ft.ElevatedButton(

            text="Gerar Planilha Modelo Light",

            icon=ft.Icons.DESCRIPTION_OUTLINED,

            on_click=self._gerar_planilha_modelo_light,

            style=ft.ButtonStyle(

                bgcolor=ft.Colors.TEAL_600,

                color=ft.Colors.WHITE

            )

        )

        

        # Dropdown de layouts
        layouts_disponiveis = listar_layouts()
        self.dropdown_layout = ft.Dropdown(
            label="Layout",
            hint_text="Selecione o layout de saída",
            options=[
                ft.dropdown.Option(key=layout["codigo"], text=layout["nome"])
                for layout in layouts_disponiveis
            ],
            on_change=self._on_layout_selecionado,
            expand=True,
            border_color=ft.Colors.BLUE_400
        )
        
        # Dropdown de formato de saída
        self.dropdown_formato = ft.Dropdown(
            label="Formato de saída",
            value="TXT",
            options=[
                ft.dropdown.Option("TXT", "TXT (Posicional com |)"),
                ft.dropdown.Option("JSON", "JSON (Array de objetos)")
            ],
            on_change=self._on_formato_selecionado,
            width=250,
            border_color=ft.Colors.BLUE_400
        )
        
        # Botão para gerar arquivo
        self.btn_gerar = ft.ElevatedButton(
            text="Gerar Arquivo",
            icon=ft.Icons.PLAY_ARROW,
            on_click=self._gerar_arquivo,
            disabled=True,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.GREEN_600,
                color=ft.Colors.WHITE
            ),
            height=50,
            width=200
        )
        
        # Área de log/feedback
        self.log_area = ft.TextField(
            label="Log de processamento",
            multiline=True,
            min_lines=8,
            max_lines=12,
            read_only=True,
            expand=True,
            border_color=ft.Colors.GREY_400,
            bgcolor=ft.Colors.WHITE
        )
        
        # Progress bar
        self.progress_bar = ft.ProgressBar(
            visible=False,
            color=ft.Colors.BLUE_600
        )
        
        # Status text
        self.status_text = ft.Text(
            value="Aguardando seleção de arquivo...",
            color=ft.Colors.GREY_700,
            size=14
        )
    
    def _construir_ui(self):
        """Monta a interface do usuário."""
        
        # Logo (ajustado para tamanho melhor e responsivo ao tema)
        logo_path = os.path.join(self.base_path, "Logos - Convcard-12.png")
        if os.path.exists(logo_path):
            self.logo_widget = ft.Image(
                src=logo_path,
                width=300,
                height=120,
                fit=ft.ImageFit.CONTAIN
            )
        else:
            self.logo_widget = ft.Container()
        
        # Header com logo, título e botão de tema
        header = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Container(expand=True),
                    self.btn_tema
                ]),
                self.logo_widget,
                ft.Text(
                    "Importação Centralizada",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLUE_800
                ),
                ft.Text(
                    "Converta arquivos Excel/CSV para TXT ou JSON",
                    size=14,
                    color=ft.Colors.GREY_600
                )
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            margin=ft.margin.only(bottom=20),
            alignment=ft.alignment.center
        )
        
        # Seção de seleção de arquivo
        secao_arquivo = ft.Container(
            content=ft.Column([
                ft.Text("1. Selecione o arquivo de entrada", weight=ft.FontWeight.BOLD, size=16),
                ft.Row([
                    self.txt_arquivo,
                    self.btn_selecionar
                ], spacing=10)
            ]),
            bgcolor=ft.Colors.WHITE,
            padding=15,
            border_radius=8,
            border=ft.border.all(1, ft.Colors.GREY_300)
        )
        
        # Seção de configuração
        secao_config = ft.Container(
            content=ft.Column([
                ft.Text("2. Configure a conversão", weight=ft.FontWeight.BOLD, size=16),
                ft.Row([
                    self.dropdown_layout,
                    self.dropdown_formato
                ], spacing=20),
                ft.Row([
                    self.btn_gerar_modelo,
                    self.btn_gerar_modelo_light
                ], spacing=10, wrap=True)
            ]),
            bgcolor=ft.Colors.WHITE,
            padding=15,
            border_radius=8,
            border=ft.border.all(1, ft.Colors.GREY_300)
        )
        
        # Seção de ação
        secao_acao = ft.Container(
            content=ft.Column([
                ft.Text("3. Gere o arquivo", weight=ft.FontWeight.BOLD, size=16),
                ft.Row([
                    self.btn_gerar,
                    self.status_text
                ], spacing=20, alignment=ft.MainAxisAlignment.START),
                self.progress_bar
            ]),
            bgcolor=ft.Colors.WHITE,
            padding=15,
            border_radius=8,
            border=ft.border.all(1, ft.Colors.GREY_300)
        )
        
        # Seção de log
        secao_log = ft.Container(
            content=ft.Column([
                ft.Text("Log", weight=ft.FontWeight.BOLD, size=16),
                self.log_area
            ]),
            bgcolor=ft.Colors.WHITE,
            padding=15,
            border_radius=8,
            border=ft.border.all(1, ft.Colors.GREY_300),
            expand=True
        )
        
        # Layout principal
        self.page.add(
            ft.Column([
                header,
                secao_arquivo,
                secao_config,
                secao_acao,
                secao_log
            ], spacing=15, expand=True)
        )
    
    def _abrir_file_picker(self, e):
        """Abre o seletor de arquivos."""
        self.file_picker.pick_files(
            dialog_title="Selecione o arquivo de entrada",
            allowed_extensions=["xlsx", "xls", "csv"],
            allow_multiple=False
        )
    
    def _on_arquivo_selecionado(self, e: ft.FilePickerResultEvent):
        """Callback quando um arquivo é selecionado."""
        if e.files and len(e.files) > 0:
            self.arquivo_selecionado = e.files[0].path
            self.txt_arquivo.value = self.arquivo_selecionado
            self._log(f"✓ Arquivo selecionado: {os.path.basename(self.arquivo_selecionado)}")
            self._atualizar_estado_botao()
            self.page.update()
    
    def _on_layout_selecionado(self, e):
        """Callback quando um layout é selecionado."""
        self.layout_selecionado = e.control.value
        layouts = listar_layouts()
        nome_layout = next((l["nome"] for l in layouts if l["codigo"] == self.layout_selecionado), "")
        self._log(f"✓ Layout selecionado: {nome_layout}")
        self._atualizar_estado_botao()
    
    def _on_formato_selecionado(self, e):
        """Callback quando um formato é selecionado."""
        self.formato_saida = e.control.value
        self._log(f"✓ Formato de saída: {self.formato_saida}")
    
    def _atualizar_estado_botao(self):
        """Atualiza o estado do botão gerar."""
        pode_gerar = bool(self.arquivo_selecionado and self.layout_selecionado)
        self.btn_gerar.disabled = not pode_gerar
        
        if pode_gerar:
            self.status_text.value = "Pronto para gerar!"
            self.status_text.color = ft.Colors.GREEN_700
        else:
            self.status_text.value = "Selecione arquivo e layout"
            self.status_text.color = ft.Colors.GREY_700
        
        self.page.update()
    
    def _log(self, mensagem: str):
        """Adiciona mensagem ao log."""
        texto_atual = self.log_area.value or ""
        self.log_area.value = f"{texto_atual}{mensagem}\n"
        self.page.update()
    
    def _gerar_arquivo(self, e):
        """Processa o arquivo e abre diálogo para salvar."""
        if not self.arquivo_selecionado or not self.layout_selecionado:
            self._log("❌ Erro: Selecione arquivo e layout")
            return
        
        try:
            # Mostra progresso
            self.progress_bar.visible = True
            self.btn_gerar.disabled = True
            self.status_text.value = "Processando..."
            self.status_text.color = ft.Colors.BLUE_700
            self.page.update()
            
            self._log("─" * 40)
            self._log(f"Iniciando processamento...")
            
            # 1. Ler arquivo de entrada
            self._log(f"📖 Lendo arquivo: {os.path.basename(self.arquivo_selecionado)}")
            dados = FileReader.ler_arquivo(self.arquivo_selecionado)
            self._log(f"   └─ {len(dados)} registros encontrados")
            self._log(f"   └─ Colunas: {', '.join(dados.columns[:5])}{'...' if len(dados.columns) > 5 else ''}")
            
            # 2. Processar com o layout selecionado
            self._log(f"⚙️ Processando com Layout {self.layout_selecionado}...")
            layout = obter_layout(self.layout_selecionado, dados)
            
            # 3. Validar dados linha por linha
            self._log(f"🔍 Validando dados...")
            sucesso, erros, avisos = layout.validar_dados()
            
            # Exibir avisos se houver
            if avisos:
                self._log(f"⚠️ {len(avisos)} aviso(s) encontrado(s):")
                for aviso in avisos[:10]:  # Limita a 10 avisos
                    self._log(f"   ⚠️ {aviso}")
                if len(avisos) > 10:
                    self._log(f"   ... e mais {len(avisos) - 10} aviso(s)")
            
            # Se houver erros, reporta TODOS e PARA o processamento
            if not sucesso:
                self._log(f"❌ {len(erros)} erro(s) encontrado(s). Processamento interrompido.")
                self._log(f"")
                self._log(f"Detalhes dos erros:")
                # Mostra TODOS os erros sem limitar
                for idx, erro in enumerate(erros, 1):
                    self._log(f"   {idx}. {erro}")
                self._log(f"")
                self._log(f"⚠️ Corrija os erros acima e tente novamente.")
                
                self.status_text.value = f"{len(erros)} erro(s) - arquivo não gerado"
                self.status_text.color = ft.Colors.RED_700
                self.progress_bar.visible = False
                self.btn_gerar.disabled = False
                self.page.update()
                return
            
            self._log(f"✅ Validação concluída - todas as linhas estão corretas!")
            
            # 4. Gerar conteúdo (só chega aqui se não houver erros)
            if self.formato_saida == "TXT":
                self.conteudo_processado = layout.processar()
                self.dados_processados = None
            else:
                self.dados_processados = layout.processar_para_json()
                self.conteudo_processado = None
            
            self._log(f"✅ Processamento concluído!")
            self._log(f"💾 Escolha onde salvar o arquivo...")
            
            # 4. Abrir diálogo para escolher onde salvar
            extensao = "txt" if self.formato_saida == "TXT" else "json"
            nome_sugerido = os.path.splitext(os.path.basename(self.arquivo_selecionado))[0]
            nome_sugerido = f"{nome_sugerido}_layout{self.layout_selecionado}.{extensao}"
            
            self.save_picker.save_file(
                dialog_title="Salvar arquivo como",
                file_name=nome_sugerido,
                allowed_extensions=[extensao]
            )
            
        except Exception as ex:
            self._log(f"❌ Erro: {str(ex)}")
            self.status_text.value = "Erro no processamento"
            self.status_text.color = ft.Colors.RED_700
            self.progress_bar.visible = False
            self.btn_gerar.disabled = False
            
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Erro: {str(ex)}"),
                bgcolor=ft.Colors.RED_600
            )
            self.page.snack_bar.open = True
            self.page.update()
    
    def _on_local_salvar_selecionado(self, e: ft.FilePickerResultEvent):
        """Callback quando o usuário escolhe onde salvar."""
        try:
            if e.path:
                caminho_saida = e.path
                
                # Salvar arquivo
                if self.formato_saida == "TXT" and self.conteudo_processado:
                    resultado = FileWriter.escrever_txt(self.conteudo_processado, caminho_saida)
                elif self.dados_processados:
                    resultado = FileWriter.escrever_json(self.dados_processados, caminho_saida)
                else:
                    raise Exception("Nenhum dado processado para salvar")
                
                if resultado["sucesso"]:
                    self._log(f"✅ Arquivo salvo com sucesso!")
                    self._log(f"   └─ Caminho: {caminho_saida}")
                    self._log(f"   └─ Tamanho: {resultado['tamanho_bytes']} bytes")
                    
                    self.status_text.value = "Concluído com sucesso!"
                    self.status_text.color = ft.Colors.GREEN_700
                    
                    self.page.snack_bar = ft.SnackBar(
                        content=ft.Text(f"Arquivo salvo: {os.path.basename(caminho_saida)}"),
                        bgcolor=ft.Colors.GREEN_600
                    )
                    self.page.snack_bar.open = True
                else:
                    raise Exception(resultado["mensagem"])
            else:
                self._log("⚠️ Salvamento cancelado pelo usuário")
                self.status_text.value = "Salvamento cancelado"
                self.status_text.color = ft.Colors.ORANGE_700
                
        except Exception as ex:
            self._log(f"❌ Erro ao salvar: {str(ex)}")
            self.status_text.value = "Erro ao salvar"
            self.status_text.color = ft.Colors.RED_700
            
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Erro: {str(ex)}"),
                bgcolor=ft.Colors.RED_600
            )
            self.page.snack_bar.open = True
        
        finally:
            self.progress_bar.visible = False
            self.btn_gerar.disabled = False
            self.conteudo_processado = None
            self.dados_processados = None
            self.page.update()
    
    def _gerar_planilha_modelo(self, e):
        """Gera planilha modelo Excel com colunas do layout selecionado."""
        if not self.layout_selecionado:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text("Selecione um layout primeiro"),
                bgcolor=ft.Colors.ORANGE_600
            )
            self.page.snack_bar.open = True
            self.page.update()
            return
        
        try:
            # Obter layout
            layout_info = None
            from src.layouts import LAYOUTS_DISPONIVEIS
            if self.layout_selecionado in LAYOUTS_DISPONIVEIS:
                layout_class = LAYOUTS_DISPONIVEIS[self.layout_selecionado]["classe"]
                
                # Pegar TODOS os campos do layout (incluindo 'layout')
                if hasattr(layout_class, 'CAMPOS'):
                    colunas = layout_class.CAMPOS  # Agora inclui a coluna 'layout'
                else:
                    raise Exception("Layout não possui definição de campos")
                
                # Criar DataFrame vazio com as colunas
                df_modelo = pd.DataFrame(columns=colunas)
                
                # Abrir diálogo para salvar
                nome_arquivo = f"modelo_layout_{self.layout_selecionado}.xlsx"
                self.modelo_picker.save_file(
                    dialog_title="Salvar planilha modelo",
                    file_name=nome_arquivo,
                    allowed_extensions=["xlsx"]
                )
                
                # Armazenar temporariamente
                self.df_modelo_temp = df_modelo
                
        except Exception as ex:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Erro ao gerar modelo: {str(ex)}"),
                bgcolor=ft.Colors.RED_600
            )
            self.page.snack_bar.open = True
            self.page.update()
    
    def _on_modelo_salvo(self, e: ft.FilePickerResultEvent):
        """Callback quando usuário escolhe onde salvar planilha modelo."""
        if e.path and hasattr(self, 'df_modelo_temp'):
            try:
                # Salvar Excel
                self.df_modelo_temp.to_excel(e.path, index=False, engine='openpyxl')
                
                self._log(f"✅ Planilha modelo gerada!")
                self._log(f"   └─ Caminho: {e.path}")
                self._log(f"   └─ Colunas: {len(self.df_modelo_temp.columns)}")
                
                self.page.snack_bar = ft.SnackBar(
                    content=ft.Text(f"Planilha modelo salva: {os.path.basename(e.path)}"),
                    bgcolor=ft.Colors.GREEN_600
                )
                self.page.snack_bar.open = True
                
                # Limpar temp
                delattr(self, 'df_modelo_temp')
                
            except Exception as ex:
                self.page.snack_bar = ft.SnackBar(
                    content=ft.Text(f"Erro ao salvar: {str(ex)}"),
                    bgcolor=ft.Colors.RED_600
                )
                self.page.snack_bar.open = True
        
        self.page.update()


    

    def _gerar_planilha_modelo_light(self, e):
        """Gera planilha modelo Excel Light com apenas colunas obrigatórias + email e celular."""
        if not self.layout_selecionado:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text("Selecione um layout primeiro"),
                bgcolor=ft.Colors.ORANGE_600
            )
            self.page.snack_bar.open = True
            self.page.update()
            return
        
        try:
            from src.layouts import LAYOUTS_DISPONIVEIS
            if self.layout_selecionado in LAYOUTS_DISPONIVEIS:
                layout_class = LAYOUTS_DISPONIVEIS[self.layout_selecionado]["classe"]
                
                # Criar DataFrame temporário com todos os campos para instanciar
                if hasattr(layout_class, "CAMPOS"):
                    df_temp = pd.DataFrame(columns=layout_class.CAMPOS)
                    layout_instance = layout_class(df_temp)
                    
                    # Pegar campos obrigatórios + "layout"
                    colunas = ["layout"] + layout_instance.colunas_obrigatorias
                    
                    # Para layouts de cadastro (07, 01), adicionar sempre email e celular
                    if self.layout_selecionado in ["07", "01"]:
                        if "nom_email" not in colunas:
                            colunas.append("nom_email")
                        if "num_celular" not in colunas:
                            colunas.append("num_celular")
                else:
                    raise Exception("Layout não possui definição de campos")
                
                # Criar DataFrame vazio com apenas colunas selecionadas
                df_modelo_light = pd.DataFrame(columns=colunas)
                
                # Abrir diálogo para salvar
                nome_arquivo = f"modelo_light_layout_{self.layout_selecionado}.xlsx"
                self.modelo_light_picker.save_file(
                    dialog_title="Salvar planilha modelo light",
                    file_name=nome_arquivo,
                    allowed_extensions=["xlsx"]
                )
                
                # Armazenar temporariamente
                self.df_modelo_light_temp = df_modelo_light
                
        except Exception as ex:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Erro ao gerar modelo light: {str(ex)}"),
                bgcolor=ft.Colors.RED_600
            )
            self.page.snack_bar.open = True
            self.page.update()
    
    def _on_modelo_light_salvo(self, e: ft.FilePickerResultEvent):

        """Callback quando usuário escolhe onde salvar planilha modelo light."""

        if e.path and hasattr(self, "df_modelo_light_temp"):

            try:

                # Salvar Excel

                self.df_modelo_light_temp.to_excel(e.path, index=False, engine="openpyxl")

                

                self._log(f"✅ Planilha modelo light gerada!")

                self._log(f"   └─ Caminho: {e.path}")

                self._log(f"   └─ Colunas (apenas obrigatórias): {len(self.df_modelo_light_temp.columns)}")

                

                self.page.snack_bar = ft.SnackBar(

                    content=ft.Text(f"Planilha modelo light salva: {os.path.basename(e.path)}"),

                    bgcolor=ft.Colors.GREEN_600

                )

                self.page.snack_bar.open = True

                

                # Limpar temp

                delattr(self, "df_modelo_light_temp")

                

            except Exception as ex:

                self.page.snack_bar = ft.SnackBar(

                    content=ft.Text(f"Erro ao salvar: {str(ex)}"),

                    bgcolor=ft.Colors.RED_600

                )

                self.page.snack_bar.open = True

        

        self.page.update()



def main(page: ft.Page):
    """Função principal da aplicação."""
    ETLApp(page)
    

    def _gerar_planilha_modelo_light(self, e):

        """Gera planilha modelo Excel Light com apenas colunas obrigatórias."""

        if not self.layout_selecionado:

            self.page.snack_bar = ft.SnackBar(

                content=ft.Text("Selecione um layout primeiro"),

                bgcolor=ft.Colors.ORANGE_600

            )

            self.page.snack_bar.open = True

            self.page.update()

            return

        

        try:

            # Obter layout

            from src.layouts import LAYOUTS_DISPONIVEIS

            if self.layout_selecionado in LAYOUTS_DISPONIVEIS:

                layout_class = LAYOUTS_DISPONIVEIS[self.layout_selecionado]["classe"]

                

                # Criar instância temporária para acessar colunas_obrigatorias

                import pandas as pd

                df_temp = pd.DataFrame()

                layout_instance = layout_class(df_temp)

                

                # Pegar apenas campos obrigatórios + campo "layout"

                colunas = ["layout"] + layout_instance.colunas_obrigatorias

                

                # Criar DataFrame vazio com apenas as colunas obrigatórias

                df_modelo_light = pd.DataFrame(columns=colunas)

                

                # Abrir diálogo para salvar

                nome_arquivo = f"modelo_light_layout_{self.layout_selecionado}.xlsx"

                self.modelo_light_picker.save_file(

                    dialog_title="Salvar planilha modelo light",

                    file_name=nome_arquivo,

                    allowed_extensions=["xlsx"]

                )

                

                # Armazenar temporariamente

                self.df_modelo_light_temp = df_modelo_light

                

        except Exception as ex:

            self.page.snack_bar = ft.SnackBar(

                content=ft.Text(f"Erro ao gerar modelo light: {str(ex)}"),

                bgcolor=ft.Colors.RED_600

            )

            self.page.snack_bar.open = True

            self.page.update()

    

    def _on_modelo_light_salvo(self, e: ft.FilePickerResultEvent):

        """Callback quando usuário escolhe onde salvar planilha modelo light."""

        if e.path and hasattr(self, "df_modelo_light_temp"):

            try:

                # Salvar Excel

                self.df_modelo_light_temp.to_excel(e.path, index=False, engine="openpyxl")

                

                self._log(f"✅ Planilha modelo light gerada!")

                self._log(f"   └─ Caminho: {e.path}")

                self._log(f"   └─ Colunas (apenas obrigatórias): {len(self.df_modelo_light_temp.columns)}")

                

                self.page.snack_bar = ft.SnackBar(

                    content=ft.Text(f"Planilha modelo light salva: {os.path.basename(e.path)}"),

                    bgcolor=ft.Colors.GREEN_600

                )

                self.page.snack_bar.open = True

                

                # Limpar temp

                delattr(self, "df_modelo_light_temp")

                

            except Exception as ex:

                self.page.snack_bar = ft.SnackBar(

                    content=ft.Text(f"Erro ao salvar: {str(ex)}"),

                    bgcolor=ft.Colors.RED_600

                )

                self.page.snack_bar.open = True

        

        self.page.update()

