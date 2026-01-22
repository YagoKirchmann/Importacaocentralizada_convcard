"""
ETL Conversor de Layouts Bancários
Ponto de entrada principal da aplicação.
"""

import flet as ft
from src.ui.app import main


if __name__ == "__main__":
    ft.app(target=main)
