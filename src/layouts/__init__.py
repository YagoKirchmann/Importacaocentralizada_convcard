# Factory Pattern para Layouts
from .base import LayoutBase
from .layout_01 import Layout01Funcionario
from .layout_02 import Layout02Situacao
from .layout_03 import Layout03Creditos
from .layout_04 import Layout04Manutencao
from .layout_05 import Layout05FuncionarioCredito
from .layout_07 import Layout07Manutencao
from .layout_08 import Layout08Captacao
from .layout_10 import Layout10PerdaRoubo
from .layout_11 import Layout11Limite
from .layout_15 import Layout15Transferencia

# Mapeamento de layouts disponíveis
LAYOUTS_DISPONIVEIS = {
    "01": {
        "classe": Layout01Funcionario,
        "nome": "Layout 01 - Importação de Funcionário",
        "descricao": "Cadastro inicial de funcionários no sistema"
    },
    "02": {
        "classe": Layout02Situacao,
        "nome": "Layout 02 - Alteração de Situação",
        "descricao": "Alteração da situação do cartão do funcionário"
    },
    "03": {
        "classe": Layout03Creditos,
        "nome": "Layout 03 - Lançamento de Créditos", 
        "descricao": "Lançamento de créditos para funcionários"
    },
    "04": {
        "classe": Layout04Manutencao,
        "nome": "Layout 04 - Manutenção de Funcionário",
        "descricao": "Atualização cadastral de funcionários"
    },
    "05": {
        "classe": Layout05FuncionarioCredito,
        "nome": "Layout 05 - Funcionário + Crédito",
        "descricao": "Importação de funcionários com lançamento de créditos"
    },
    "07": {
        "classe": Layout07Manutencao,
        "nome": "Layout 07 - Manutenção de Funcionário",
        "descricao": "Atualização cadastral de funcionários"
    },
    "08": {
        "classe": Layout08Captacao,
        "nome": "Layout 08 - Captação de Crédito",
        "descricao": "Lançamento de captação de crédito"
    },
    "10": {
        "classe": Layout10PerdaRoubo,
        "nome": "Layout 10 - Perda ou Roubo",
        "descricao": "Item 10 - Perda ou Roubo"
    },
    "11": {
        "classe": Layout11Limite,
        "nome": "Layout 11 - Alteração de Limite",
        "descricao": "Alteração do limite de crédito do funcionário"
    },
    "15": {
        "classe": Layout15Transferencia,
        "nome": "Layout 15 - Importação transferência de crédito",
        "descricao": "Transferência de crédito entre conveniadas"
    },
}


def obter_layout(codigo: str, dados):
    """
    Factory method para obter instância do layout correto.
    
    Args:
        codigo: Código do layout (ex: "01", "03")
        dados: DataFrame com os dados a processar
        
    Returns:
        Instância do layout correspondente
        
    Raises:
        ValueError: Se o layout não existir
    """
    if codigo not in LAYOUTS_DISPONIVEIS:
        raise ValueError(f"Layout '{codigo}' não encontrado. Layouts disponíveis: {list(LAYOUTS_DISPONIVEIS.keys())}")
    
    layout_info = LAYOUTS_DISPONIVEIS[codigo]
    return layout_info["classe"](dados)


def listar_layouts():
    """Retorna lista de layouts disponíveis para exibição na UI."""
    return [
        {"codigo": codigo, "nome": info["nome"], "descricao": info["descricao"]}
        for codigo, info in LAYOUTS_DISPONIVEIS.items()
    ]


__all__ = ['LayoutBase', 'obter_layout', 'listar_layouts', 'LAYOUTS_DISPONIVEIS']
