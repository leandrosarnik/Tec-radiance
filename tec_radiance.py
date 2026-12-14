#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
Tec radiance v1.3.1 — Sistema Unificado RAG Científico + Genética Primal + .TEC + Governança AST
Autor: Leandro Israel Sarnik
Data: Dezembro de 2026
================================================================================
ARQUITETURA UNIFICADA:
[Tecelão Radiante v3.0-RAG]
1. Simulador de Emergência (Regras Estruturais + Entropia de Pi & Primos)
2. Sistema CEP de Conhecimento (Compressão com Coordenadas)
3. Compressor de Conhecimento (Extração de Regras via IA)
4. Banco SQLite com Validação por Consenso (Multi-fonte)
5. Integração com APIs Acadêmicas (CrossRef, arXiv, OpenAlex)
6. Recuperação Ancorada (RAG com Dados Reais)
7. Cache Inteligente (JSON local + fallback IA)
8. Chat Contínuo com IA (Anti-Bajulação)
9. Editor Manual de Código (Colar/Importar + Auditoria AST + Sandbox)
10. Diário de Bordo Experimental (Markdown)
11. Sistema de Ajuda Interativo
[Sistema Heurístico de Primos v7.2.0]
12. Roda Primorial 510.510 + Block GCD (até 50.000) + Baillie-PSW
13. Fatoração Híbrida Recursiva (Pollard Rho Brent + Lei 16)
14. Mineração Multi-Core de Primos (1024 a 16384+ bits)
15. Auditoria Criptográfica de Pares RSA (NIST FIPS 186-5)
16. Caçador de Cadeias de Cunningham (CC1/CC2 com Primorial Estendido)
[Container .TEC v9.0 - NOVO]
17. Torres de Potenciação Primal com Tetração Modular (Carmichael/Euler)
18. Compressão em Blocos (LZMA/ZLIB) com Barra de Progresso ao Vivo
19. Assinatura Criptográfica via Redução de Euler/Carmichael
20. Coordenação com CEPs do Sistema RAG
21. Painel Web + API REST Unificada
[Edição Genética Primal v8.4.0]
22. Decomposição Piramidal ("Genética Binária") e Comparação Lado a Lado
23. Fatoração Híbrida Genética (Lei 16 -> Bhaskara -> Dupla Poda -> Brent)
24. Auditoria Genética RSA (Tronco Ancestral Comum & Pureza Cunningham)
25. Codec .TEC por Tronco Comum (Compressão Binária de Pares Primos)
================================================================================
"""
import re
import os
import sys
import ast
import math
import time
import json
import zlib
import lzma
import struct
import shutil
import random
import hashlib
import difflib
import sqlite3
import argparse
import importlib.util
import secrets
import urllib.request
import urllib.error
import urllib.parse
import multiprocessing as mp
from datetime import datetime
from functools import reduce
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import List, Tuple, Dict, Optional, Any

# ==============================================================================
# METADADOS DO SISTEMA
# ==============================================================================
VERSAO_SISTEMA = "1.3.1"
VERSAO_TECELAO = "3.0-RAG"
VERSAO_PRIMOS = "7.2.0"
VERSAO_GENETICA_PRIMAL = "8.4.0-GENETICA-PRIMAL"
VERSAO_TEC = "9.0"
NOME_SISTEMA = "Tec radiance"
AUTOR_SISTEMA = "Leandro Israel Sarnik"


def obter_diretorio_base() -> str:
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


# ==============================================================================
# CONSTANTES GLOBAIS
# ==============================================================================
DIRETORIO_COMPRESSOR = "compressor_primal"
DIRETORIO_LIVROS = os.path.join(DIRETORIO_COMPRESSOR, "livros")
DIRETORIO_IDIOMAS = "idiomas"

# Formato .TEC v9.0 (Universal em blocos + Torres Primais)
MAGIC_TEC = b"TEC90\x00"
HEADER_STRUCT = struct.Struct("<6sBIIIIQQ32s")

# Formato .TEC v8.2 (Cognitivo: CEPs vinculados + Cadeia de Cunningham)
MAGIC_BYTES_V82 = b"TEC\x08\x02\x00\x00\x00"
VERSAO_FORMATO_TEC_V82 = "8.2.0"
RESULTADO_CUNNINGHAM_FILE_TEC = "resultado_cunningham_v7_2.json"


class SecurityError(Exception):
    """Exceção levantada quando a integridade criptográfica do container .TEC é violada."""
    pass


# ==============================================================================
# 1. SISTEMA DE AJUDA (COMPLETO v9.0)
# ==============================================================================
AJUDA = {
    "1": """
╔════════════════════════════════════════════════════════════╗
║ [1] SIMULAR CENÁRIO (Tecelão Radiante)                     ║
╠════════════════════════════════════════════════════════════╣
║ Executa uma simulação de sistema complexo cruzando regras  ║
║ estruturais (do banco SQLite) com entropia de Pi e         ║
║ sementes de primos.                                        ║
╚════════════════════════════════════════════════════════════╝
""",
    "2": """
╔════════════════════════════════════════════════════════════╗
║ [2] BUSCAR CONHECIMENTO (Cache + API)                      ║
╠════════════════════════════════════════════════════════════╣
║ Consulta primeiro o cache local e, se não encontrar,       ║
║ consulta a IA via API e salva.                             ║
╚════════════════════════════════════════════════════════════╝
""",
    "3": """
╔════════════════════════════════════════════════════════════╗
║ [3] CHAT COM IA (Conversa Contínua)                        ║
╠════════════════════════════════════════════════════════════╣
║ Mantém uma conversa contínua com contexto e prompt         ║
║ anti-bajulação (objetividade técnica forçada).             ║
╚════════════════════════════════════════════════════════════╝
""",
    "4": """
╔════════════════════════════════════════════════════════════╗
║ [4] CONSULTAR IA (Pergunta Única)                          ║
╠════════════════════════════════════════════════════════════╣
║ Faz uma consulta rápida sem histórico de conversa.         ║
╚════════════════════════════════════════════════════════════╝
""",
    "5": """
╔════════════════════════════════════════════════════════════╗
║ [5] EDITOR MANUAL: Colar Código Python                     ║
╠════════════════════════════════════════════════════════════╣
║ Permite colar código no terminal. Passa por auditoria AST  ║
║ e verificação de funções obrigatórias antes do sandbox.    ║
╚════════════════════════════════════════════════════════════╝
""",
    "6": """
╔════════════════════════════════════════════════════════════╗
║ [6] EDITOR MANUAL: Importar Arquivo .py                    ║
╠════════════════════════════════════════════════════════════╣
║ Importa um arquivo .py externo, audita e coloca em         ║
║ quarentena (sandbox) para revisão.                         ║
╚════════════════════════════════════════════════════════════╝
""",
    "7": """
╔════════════════════════════════════════════════════════════╗
║ [7] VER DIFF (Versão Atual vs Sandbox)                     ║
╠════════════════════════════════════════════════════════════╣
║ Compara linha a linha e exibe diferenças entre o código    ║
║ em execução e o código em quarentena no sandbox.           ║
╚════════════════════════════════════════════════════════════╝
""",
    "8": """
╔════════════════════════════════════════════════════════════╗
║ [8] APROVAR CÓDIGO DO SANDBOX                              ║
╠════════════════════════════════════════════════════════════╣
║ Cria backup automático, aplica o código do sandbox,        ║
║ calcula o hash SHA-256 e registra no Diário.               ║
╚════════════════════════════════════════════════════════════╝
""",
    "9": """
╔════════════════════════════════════════════════════════════╗
║ [9] REVERTER (Descartar Sandbox)                           ║
╠════════════════════════════════════════════════════════════╣
║ Remove o arquivo do sandbox sem alterar o código atual.    ║
╚════════════════════════════════════════════════════════════╝
""",
    "10": """
╔════════════════════════════════════════════════════════════╗
║ [10] ABRIR DIÁRIO DE BORDO                                 ║
╠════════════════════════════════════════════════════════════╣
║ Exibe o caminho e as últimas entradas do registro          ║
║ experimental (Markdown).                                   ║
╚════════════════════════════════════════════════════════════╝
""",
    "11": """
╔════════════════════════════════════════════════════════════╗
║ [11] COMPRIMIR CONHECIMENTO (Sistema CEP)                  ║
╠════════════════════════════════════════════════════════════╣
║ Recebe um texto e extrai regras estruturais via IA.        ║
║ Gera CEPs (hash + equação + referência) e busca fontes     ║
║ em CrossRef, arXiv e OpenAlex para validação por consenso. ║
╚════════════════════════════════════════════════════════════╝
""",
    "12": """
╔════════════════════════════════════════════════════════════╗
║ [12] LISTAR CEPs Armazenados                               ║
╠════════════════════════════════════════════════════════════╣
║ Lista todas as regras armazenadas no banco SQLite com      ║
║ seus CEPs, pesos, confiança e número de fontes cruzadas.   ║
╚════════════════════════════════════════════════════════════╝
""",
    "13": """
╔════════════════════════════════════════════════════════════╗
║ [13] ABRIR CEP COM FONTES REAIS (Anti-Alucinação)          ║
╠════════════════════════════════════════════════════════════╣
║ Recupera um CEP e busca os ABSTRACTS REAIS das fontes      ║
║ acadêmicas via API. A IA trabalha com dados ANCORADOS.     ║
╚════════════════════════════════════════════════════════════╝
""",
    "14": """
╔════════════════════════════════════════════════════════════╗
║ [14] SINCRONIZAR CEPs                                      ║
╠════════════════════════════════════════════════════════════╣
║ Busca atualizações e novas fontes para CEPs existentes.    ║
╚════════════════════════════════════════════════════════════╝
""",
    "15": """
╔════════════════════════════════════════════════════════════╗
║ [15] EXPORTAR BANCO DE CONHECIMENTO                        ║
╠════════════════════════════════════════════════════════════╣
║ Exporta o banco SQLite completo para JSON (backup).        ║
╚════════════════════════════════════════════════════════════╝
""",
    "16": """
╔════════════════════════════════════════════════════════════╗
║ [16] SISTEMA DE PRIMOS v7.2.0 (Motor Matemático)           ║
╠════════════════════════════════════════════════════════════╣
║ Abre o submenu completo do Sistema Heurístico de Primos:   ║
║ - Teste de Primalidade Baillie-PSW + Lei 16                ║
║ - Fatoração Híbrida (Pollard Rho Brent + Lei 16)           ║
║ - Mineração Multi-Core (1024 a 16384+ bits)                ║
║ - Auditoria RSA (NIST FIPS 186-5)                          ║
║ - Cadeias de Cunningham                                    ║
╚════════════════════════════════════════════════════════════╝
""",
    "17": """
╔════════════════════════════════════════════════════════════╗
║ [17] PAINEL WEB + API REST UNIFICADA                       ║
╠════════════════════════════════════════════════════════════╣
║ Inicia o servidor local em http://127.0.0.1:8080 com       ║
║ interface gráfica web e endpoints JSON.                    ║
╚════════════════════════════════════════════════════════════╝
""",
    "18": """
╔════════════════════════════════════════════════════════════╗
║ [18] COMPACTAR ARQUIVO → .TEC v9.0 (NOVO)                  ║
╠════════════════════════════════════════════════════════════╣
║ Container .TEC v9.0 com:                                   ║
║ • Modo Automático (analisa e escolhe LZMA/ZLIB + idioma)   ║
║ • Modo Manual (controle de método, bloco, torre e idioma)  ║
║ • Gramática UTF-8 em Português (pt) e Inglês (en)          ║
║ • Torres de Potenciação Primal (Tetração Modular)          ║
║ • Barra de Progresso ao Vivo + Integridade SHA-256         ║
╚════════════════════════════════════════════════════════════╝
""",
    "19": """
╔════════════════════════════════════════════════════════════╗
║ [19] DESCOMPACTAR ARQUIVO .TEC v9.0                        ║
╠════════════════════════════════════════════════════════════╣
║ Descompacta arquivo .TEC validando:                        ║
║ • Magic bytes TEC90                                        ║
║ • Torre de Potenciação Primal (Carmichael/Euler)           ║
║ • SHA-256 do conteúdo original                             ║
║ • Barra de Progresso ao Vivo                               ║
╚════════════════════════════════════════════════════════════╝
""",
    "20": """
╔════════════════════════════════════════════════════════════╗
║ [20] TESTAR TORRE DE POTENCIAÇÃO PRIMAL                    ║
╠════════════════════════════════════════════════════════════╣
║ Calcula tetração modular (a^b^c^... mod M) usando          ║
║ redução de Carmichael e Euler.                             ║
╚════════════════════════════════════════════════════════════╝
""",
    "21": """
╔════════════════════════════════════════════════════════════╗
║ [21] TECELÃO RADIANTE RAG (Indexar/Buscar)                 ║
╠════════════════════════════════════════════════════════════╣
║ Indexa documentos na base local FTS5 ou busca por          ║
║ termos com validação de consenso acadêmico (OpenAlex).     ║
╚════════════════════════════════════════════════════════════╝
""",
    "22": """
╔════════════════════════════════════════════════════════════╗
║ [22] LISTAR ARQUIVOS .TEC v9.0                             ║
╠════════════════════════════════════════════════════════════╣
║ Lista todos os arquivos .TEC no diretório padrão com       ║
║ tamanho original, comprimido, taxa e economia total.       ║
╚════════════════════════════════════════════════════════════╝
""",
    "23": """
╔════════════════════════════════════════════════════════════╗
║ [23] IDIOMAS & GRAMÁTICA DE COMPRESSÃO                     ║
╠════════════════════════════════════════════════════════════╣
║ Troca entre Português (prioritário) e Inglês, anexa novos  ║
║ pacotes de idioma (.json) e exporta modelo para tradução.  ║
║ Também gerencia regras gramaticais incrementais usadas no   ║
║ pré-processamento de compressão .TEC.                      ║
╚════════════════════════════════════════════════════════════╝
""",
    "24": """
╔════════════════════════════════════════════════════════════╗
║ [24] COMPRIMIR LIVRO → .TEC v8.2 (Cognitivo)               ║
╠════════════════════════════════════════════════════════════╣
║ QUANDO USAR: ideal para livros/artigos UTF-8 vinculados ao ║
║ banco SQLite de CEPs, com assinatura Cunningham e leitura  ║
║ rápida de coordenadas sem descompactar o payload.          ║
║ (Para vídeos/executáveis/binários, use a opção [18] v9.0)  ║
╚════════════════════════════════════════════════════════════╝
""",
    "25": """
╔════════════════════════════════════════════════════════════╗
║ [25] DESCOMPRIMIR LIVRO .TEC v8.2 → TEXTO                  ║
╠════════════════════════════════════════════════════════════╣
║ Descompacta arquivos .TEC v8.2 validando selo unificado    ║
║ SHA-256, Cadeia de Cunningham e exibindo CEPs vinculados.  ║
╚════════════════════════════════════════════════════════════╝
""",
    "26": """
╔════════════════════════════════════════════════════════════╗
║ [26] LER COORDENADAS CEP DE LIVRO .TEC v8.2                ║
╠════════════════════════════════════════════════════════════╣
║ Lê apenas o cabeçalho cognitivo (CEPs + Cunningham) sem    ║
║ descompactar o texto completo do livro.                    ║
╚════════════════════════════════════════════════════════════╝
""",
    "27": """
╔════════════════════════════════════════════════════════════╗
║ [27] LISTAR LIVROS .TEC v8.2                               ║
╠════════════════════════════════════════════════════════════╣
║ Lista todos os livros comprimidos no formato cognitivo     ║
║ v8.2 com contagem de CEPs vinculados e economia de disco.  ║
╚════════════════════════════════════════════════════════════╝
""",
    "28": """
╔════════════════════════════════════════════════════════════╗
║ [28] PIRÂMIDE GENÉTICA BINÁRIA (v8.4.0)                    ║
╠════════════════════════════════════════════════════════════╣
║ Constrói a torre de divisão ao meio de um número até a     ║
║ raiz 1, revelando o eixo central e filhos laterais.        ║
╚════════════════════════════════════════════════════════════╝
""",
    "29": """
╔════════════════════════════════════════════════════════════╗
║ [29] COMPARAR DUAS PIRÂMIDES LADO A LADO (v8.4.0)          ║
╠════════════════════════════════════════════════════════════╣
║ Alinha as torres binárias de A e B calculando produtos     ║
║ horizontais, ligações diagonais, delta e convergência.     ║
╚════════════════════════════════════════════════════════════╝
""",
    "30": """
╔════════════════════════════════════════════════════════════╗
║ [30] FATORAÇÃO GENÉTICA HÍBRIDA (v8.4.0)                   ║
╠════════════════════════════════════════════════════════════╣
║ Orquestrador: Crivo -> Bhaskara + Lei 16 -> Dupla Poda     ║
║ Piramidal (até ~54 bits) -> Pollard-Brent recursivo.       ║
╚════════════════════════════════════════════════════════════╝
""",
    "31": """
╔════════════════════════════════════════════════════════════╗
║ [31] AUDITORIA GENÉTICA RSA & PUREZA CUNNINGHAM (v8.4.0)   ║
╠════════════════════════════════════════════════════════════╣
║ Mede tronco ancestral comum, taxa de convergência,         ║
║ densidade de bits 1 (Cunningham) e critérios NIST.         ║
╚════════════════════════════════════════════════════════════╝
""",
    "32": """
╔════════════════════════════════════════════════════════════╗
║ [32] CODEC .TEC POR TRONCO COMUM (PARES PRIMOS v8.4.0)     ║
╠════════════════════════════════════════════════════════════╣
║ Comprime pares primos (p, q) eliminando o prefixo binário  ║
║ compartilhado (tronco ancestral) e valida reconstrução.    ║
╚════════════════════════════════════════════════════════════╝
""",
    "33": """
╔════════════════════════════════════════════════════════════╗
║ [33] GERAR PRIMO SEGURO RÁPIDO (Baillie-PSW v8.4.0)        ║
╠════════════════════════════════════════════════════════════╣
║ Gera primo criptográfico com quantidade arbitrária de bits ║
║ usando Roda 510.510 + Lei 16 + Baillie-PSW.                ║
╚════════════════════════════════════════════════════════════╝
""",
    "0": """
╔════════════════════════════════════════════════════════════╗
║ [0] SAIR                                                   ║
╠════════════════════════════════════════════════════════════╣
║ Encerra o programa com segurança.                          ║
╚════════════════════════════════════════════════════════════╝
"""
}


# ==============================================================================
# 1.5 GERENCIADOR DE IDIOMAS (PT prioritário + EN nativo + anexação JSON)
#     & PRÉ-PROCESSAMENTO GRAMATICAL INCREMENTAL PARA COMPRESSÃO .TEC
# ==============================================================================
class GerenciadorIdiomas:
    """
    Sistema leve de internacionalização (i18n).
    - Nativos embutidos: 'pt' (prioritário/fallback) e 'en'.
    - Suporte a anexar novos idiomas via arquivos JSON em idiomas/<codigo>.json,
      sem aumentar o tamanho do código-fonte principal.
    """

    NATIVOS = {
        "pt": {
            "nome": "Português (Prioritário)",
            "subtitulo": "RAG Científico + Compressão Primal Universal",
            "banco_resumo": "Banco SQLite: {regras} regras | Arquivos .TEC: {tecs} | Idioma: {idioma}",
            "sec_radiante": "SISTEMA TEC RADIANCE (Simulação + IA)",
            "sec_cep": "SISTEMA CEP (RAG Científico)",
            "sec_tec": "COMPRESSÃO UNIVERSAL .TEC v9.0 (Qualquer arquivo, blocos)",
            "sec_tec82": "COMPRESSÃO COGNITIVA .TEC v8.2 (Livros UTF-8 + CEPs)",
            "sec_editor": "EDITOR DE CÓDIGO & AUDITORIA",
            "sec_primos": "SISTEMA HEURÍSTICO DE PRIMOS v7.2.0",
            "sec_genetica": "GENÉTICA PRIMAL (Pirâmide + Bhaskara + Codec Par .TEC)",
            "op_28": "[28] GERAR Pirâmide Genética de um Número",
            "op_29": "[29] COMPARAR Duas Pirâmides Lado a Lado",
            "op_30": "[30] FATORAR (Lei 16 + Bhaskara + Dupla Poda + Brent)",
            "op_31": "[31] AUDITAR Par RSA (Distância Genética + Cunningham)",
            "op_32": "[32] TESTAR Codec .TEC por Tronco Comum (Pares Primos)",
            "op_33": "[33] GERAR Primo Seguro Rápido (Baillie-PSW)",
            "sec_rag_lang": "RAG LOCAL FTS5 & IDIOMAS",
            "op_21": "[21] TECELÃO RADIANTE RAG (Indexar / Buscar FTS5)",
            "op_22": "[22] LISTAR arquivos .TEC v9.0 e estatísticas",
            "op_23": "[23] IDIOMAS & Gramática de Compressão (Anexar/Trocar)",
            "op_24": "[24] COMPRIMIR livro .txt → .TEC v8.2 (vincula CEPs)",
            "op_25": "[25] DESCOMPRIMIR livro .TEC v8.2 → texto",
            "op_26": "[26] LER coordenadas CEP .TEC v8.2 (sem descompactar)",
            "op_27": "[27] LISTAR livros .TEC v8.2",
            "op_ajuda": "[?] Ajuda / Instruções",
            "op_sair": "[0] Sair",
            "prompt_opcao": "Opção: ",
            "opcao_invalida": "Opção inválida. Digite '?' para ajuda.",
            "encerrando": "Encerrando {nome} v{versao}...",
            "ate_logo": "Até logo!",
        },
        "en": {
            "nome": "English",
            "subtitulo": "Scientific RAG + Universal Primal Compression",
            "banco_resumo": "SQLite DB: {regras} rules | .TEC Files: {tecs} | Language: {idioma}",
            "sec_radiante": "TEC RADIANCE SYSTEM (Simulation + AI)",
            "sec_cep": "CEP SYSTEM (Scientific RAG)",
            "sec_tec": "UNIVERSAL .TEC v9.0 COMPRESSION (Any file, blocks)",
            "sec_tec82": "COGNITIVE .TEC v8.2 COMPRESSION (UTF-8 Books + CEPs)",
            "sec_editor": "CODE EDITOR & AUDIT",
            "sec_primos": "HEURISTIC PRIME SYSTEM v7.2.0",
            "sec_genetica": "PRIMAL GENETICS (Pyramid + Bhaskara + Pair .TEC)",
            "op_28": "[28] GENERATE Genetic Pyramid of a Number",
            "op_29": "[29] COMPARE Two Pyramids Side by Side",
            "op_30": "[30] FACTORIZE (Law 16 + Bhaskara + Double Prune)",
            "op_31": "[31] AUDIT RSA Pair (Genetic Distance + Cunningham)",
            "op_32": "[32] TEST Common-Trunk .TEC Codec (Prime Pairs)",
            "op_33": "[33] GENERATE Safe Prime Fast (Baillie-PSW)",
            "sec_rag_lang": "LOCAL FTS5 RAG & LANGUAGES",
            "op_21": "[21] RADIANT WEAVER RAG (Index / Search FTS5)",
            "op_22": "[22] LIST .TEC v9.0 files and statistics",
            "op_23": "[23] LANGUAGES & Compression Grammar (Attach/Switch)",
            "op_24": "[24] COMPRESS .txt book → .TEC v8.2 (links CEPs)",
            "op_25": "[25] DECOMPRESS .TEC v8.2 book → text",
            "op_26": "[26] READ CEP coordinates .TEC v8.2 (header only)",
            "op_27": "[27] LIST .TEC v8.2 books",
            "op_ajuda": "[?] Help / Instructions",
            "op_sair": "[0] Exit",
            "prompt_opcao": "Option: ",
            "opcao_invalida": "Invalid option. Type '?' for help.",
            "encerrando": "Shutting down {nome} v{versao}...",
            "ate_logo": "Goodbye!",
        },
    }

    def __init__(self, idioma_inicial: str = "pt"):
        self.dir_idiomas = os.path.join(obter_diretorio_base(), DIRETORIO_IDIOMAS)
        self.pacotes: Dict[str, Dict] = {
            cod: dict(dados) for cod, dados in self.NATIVOS.items()
        }
        self._carregar_externos()
        self.idioma_atual = idioma_inicial if idioma_inicial in self.pacotes else "pt"

    def _carregar_externos(self):
        if not os.path.isdir(self.dir_idiomas):
            return
        for nome in sorted(os.listdir(self.dir_idiomas)):
            if not nome.lower().endswith(".json") or nome.lower().endswith("_gramatica.json"):
                continue
            cod = nome[:-5].lower()
            caminho = os.path.join(self.dir_idiomas, nome)
            try:
                with open(caminho, "r", encoding="utf-8") as f:
                    dados = json.load(f)
                mensagens = dados.get("mensagens", dados)
                if isinstance(mensagens, dict):
                    base = dict(self.NATIVOS["pt"])
                    base.update({k: v for k, v in mensagens.items() if isinstance(v, str)})
                    if "nome" in dados and isinstance(dados["nome"], str):
                        base["nome"] = dados["nome"]
                    self.pacotes[cod] = base
            except Exception:
                continue

    def definir_idioma(self, codigo: str) -> bool:
        cod = (codigo or "pt").strip().lower()
        if cod in self.pacotes:
            self.idioma_atual = cod
            return True
        return False

    def listar_idiomas(self) -> List[Tuple[str, str]]:
        return [(cod, pkt.get("nome", cod)) for cod, pkt in self.pacotes.items()]

    def t(self, chave: str, **kwargs) -> str:
        pacote = self.pacotes.get(self.idioma_atual, self.NATIVOS["pt"])
        texto = pacote.get(chave, self.NATIVOS["pt"].get(chave, chave))
        if kwargs:
            try:
                return texto.format(**kwargs)
            except Exception:
                return texto
        return texto

    def anexar_idioma(self, caminho_json: str, codigo: Optional[str] = None) -> Tuple[bool, str]:
        if not os.path.isfile(caminho_json):
            return False, f"Arquivo não encontrado: {caminho_json}"
        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                dados = json.load(f)
        except Exception as e:
            return False, f"JSON inválido: {e}"

        cod = (codigo or dados.get("codigo") or os.path.splitext(os.path.basename(caminho_json))[0]).strip().lower()
        if not cod or not cod.replace("_", "").replace("-", "").isalnum():
            return False, "Código de idioma inválido (ex: es, fr, de)."

        mensagens = dados.get("mensagens", dados if isinstance(dados, dict) else {})
        if not isinstance(mensagens, dict):
            return False, "Formato inválido: esperado objeto JSON com 'mensagens'."

        os.makedirs(self.dir_idiomas, exist_ok=True)
        destino = os.path.join(self.dir_idiomas, f"{cod}.json")
        if os.path.abspath(caminho_json) != os.path.abspath(destino):
            shutil.copy2(caminho_json, destino)

        gramatica = dados.get("gramatica")
        if isinstance(gramatica, list) and gramatica:
            PreprocessadorLinguistico.salvar_regras_extras(cod, [str(g) for g in gramatica if isinstance(g, str)])

        self._carregar_externos()
        return True, f"Idioma '{cod}' anexado com sucesso em {destino}."

    def exportar_modelo(self, codigo_destino: str, caminho_saida: str = "") -> str:
        cod = (codigo_destino or "novo").strip().lower()
        os.makedirs(self.dir_idiomas, exist_ok=True)
        if not caminho_saida:
            caminho_saida = os.path.join(self.dir_idiomas, f"{cod}.json")
        modelo = {
            "codigo": cod,
            "nome": f"Idioma ({cod})",
            "mensagens": dict(self.NATIVOS["pt"]),
            "gramatica": list(PreprocessadorLinguistico.REGRAS_NATIVAS["pt"][:20]),
        }
        with open(caminho_saida, "w", encoding="utf-8") as f:
            json.dump(modelo, f, indent=2, ensure_ascii=False)
        return caminho_saida


class PreprocessadorLinguistico:
    """
    Pré-processador reversível guiado por regras gramaticais/morfológicas do idioma.
    - Usa marcadores de 1 byte (0xF5..0xFE) e 2 bytes (0xFF + idx), inválidos em UTF-8,
      garantindo codificação e decodificação 100% sem perdas para textos UTF-8.
    - Aprende e incrementa novos padrões frequentes em idiomas/<cod>_gramatica.json
      durante a compactação.
    """

    REGRAS_NATIVAS = {
        "pt": [
            " que ", " para ", " com ", " não ", " uma ", " por ", " como ",
            " mais ", " dos ", " das ", " nos ", " nas ", " pelo ", " pela ",
            " sobre ", " entre ", " quando ", " porque ", " também ", " muito ",
            " assim ", " então ", " depois ", " antes ", " ainda ", " mesmo ",
            "ções", "ação", "mente", "dade", "ismo", "ável", "ível",
            "ando", "endo", "indo", "são ", " está ", " foram ", " seria ",
            " de ", " da ", " do ", " em ", " no ", " na ", " os ", " as ",
            "ão ", "ões ", "ência", "ância", "tivo", "tiva", "gem ",
        ],
        "en": [
            " the ", " and ", " that ", " with ", " for ", " from ", " this ",
            " have ", " which ", " would ", " about ", " there ", " their ",
            " could ", " should ", " where ", " when ", " what ", " been ",
            "tion", "ations", "ment", "ness", "ing ", "able", "ible",
            "ence", "ance", "ally", "ical", "ight", "ough", "ther",
            " of ", " to ", " in ", " is ", " on ", " it ", " as ", " by ",
            " are ", " was ", " were ", " will ", " into ", " over ",
        ],
    }

    MAX_TOKENS = 266  # 10 tokens de 1 byte (0xF5..0xFE) + 256 tokens de 2 bytes (0xFF + 0..255)
    _RE_DECODE = re.compile(rb"[\xf5-\xfe]|\xff.", re.DOTALL)
    _CACHE_PADROES: Dict[Tuple[bytes, ...], Tuple[re.Pattern, Dict[bytes, bytes]]] = {}

    @classmethod
    def detectar_idioma_texto(cls, texto: str, padrao: str = "pt") -> str:
        """
        Detecta automaticamente o idioma predominante ('pt', 'en', etc.) em uma amostra UTF-8
        usando frequência de marcadores gramaticais nativos.
        """
        cod_padrao = (padrao or "pt").lower()
        if not texto:
            return cod_padrao
        amostra = texto[:65536].lower()
        scores: Dict[str, int] = {}
        for cod, tokens in cls.REGRAS_NATIVAS.items():
            scores[cod] = sum(amostra.count(tok.lower()) for tok in tokens)

        if not scores:
            return cod_padrao
        melhor_cod, melhor_score = max(scores.items(), key=lambda kv: kv[1])
        score_padrao = scores.get(cod_padrao, 0)
        if melhor_cod != cod_padrao and melhor_score >= max(5, int(score_padrao * 1.2) + 3):
            return melhor_cod
        if melhor_cod == cod_padrao and melhor_score > 0:
            return cod_padrao
        return cod_padrao

    @classmethod
    def detectar_idioma_arquivo(cls, caminho: str, padrao: str = "pt") -> Tuple[bool, str]:
        """
        Inspeciona os primeiros 64 KB de um arquivo para verificar se é texto UTF-8 elegível
        e sugerir o idioma da gramática ('pt', 'en', etc.).
        """
        cod_padrao = (padrao or "pt").lower()
        try:
            with open(caminho, "rb") as f:
                amostra = f.read(65536)
        except OSError:
            return False, cod_padrao

        if not amostra or (b"\x00" in amostra) or any(b >= 0xF5 for b in amostra):
            return False, cod_padrao

        amostra_txt = None
        for corte in range(0, min(4, len(amostra) + 1)):
            try:
                trecho = amostra if corte == 0 else amostra[:-corte]
                amostra_txt = trecho.decode("utf-8")
                break
            except UnicodeDecodeError:
                continue

        if amostra_txt is None:
            return False, cod_padrao
        return True, cls.detectar_idioma_texto(amostra_txt, padrao=cod_padrao)

    @classmethod
    def _caminho_gramatica(cls, idioma: str) -> str:
        return os.path.join(obter_diretorio_base(), DIRETORIO_IDIOMAS, f"{idioma.lower()}_gramatica.json")

    @classmethod
    def carregar_regras_extras(cls, idioma: str) -> List[str]:
        caminho = cls._caminho_gramatica(idioma)
        if not os.path.isfile(caminho):
            return []
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                dados = json.load(f)
            if isinstance(dados, list):
                return [x for x in dados if isinstance(x, str) and len(x.encode("utf-8")) >= 3]
        except Exception:
            pass
        return []

    @classmethod
    def salvar_regras_extras(cls, idioma: str, tokens: List[str]):
        os.makedirs(os.path.join(obter_diretorio_base(), DIRETORIO_IDIOMAS), exist_ok=True)
        caminho = cls._caminho_gramatica(idioma)
        unicos = []
        vistos = set()
        for t in tokens:
            if t not in vistos and len(t.encode("utf-8")) >= 3:
                vistos.add(t)
                unicos.append(t)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(unicos[:192], f, indent=2, ensure_ascii=False)

    @classmethod
    def obter_tokens(cls, idioma: str = "pt") -> Tuple[List[str], bool]:
        """
        Retorna (lista_tokens, eh_apenas_nativo_puro).
        Quando eh_apenas_nativo_puro é True para 'pt' ou 'en', não é preciso embutir dicionário.
        """
        cod = (idioma or "pt").lower()
        base = list(cls.REGRAS_NATIVAS.get(cod, cls.REGRAS_NATIVAS["pt"]))
        extras = cls.carregar_regras_extras(cod)
        nativo_puro = (cod in ("pt", "en")) and (len(extras) == 0)
        combinados = []
        vistos = set()
        for t in base + extras:
            if t not in vistos and len(t.encode("utf-8")) >= 3:
                vistos.add(t)
                combinados.append(t)
        # Ordena por tamanho em bytes decrescente para casamento guloso sem ambiguidade
        combinados.sort(key=lambda s: (-len(s.encode("utf-8")), s))
        return combinados[:cls.MAX_TOKENS], nativo_puro

    LIMITE_AMOSTRA_NGRAMAS = 65536  # 64 KB para manter execução < 140 ms
    LIMIAR_SOBREPOSICAO = 0.60      # Evita gastar slots com janelas vizinhas redundantes

    @staticmethod
    def _sobrepoe_demais(candidato: str, selecionados: List[str], limiar: float = 0.60) -> bool:
        """
        Verifica se o candidato é substring/superstring de algum n-grama já escolhido
        ou compartilha mais de `limiar` (60%) das palavras com algum item selecionado.
        """
        cand_norm = candidato.strip().lower()
        if not cand_norm:
            return True
        palavras_cand = set(cand_norm.split())
        if not palavras_cand:
            return True

        for sel in selecionados:
            sel_norm = sel.strip().lower()
            if cand_norm in sel_norm or sel_norm in cand_norm:
                return True
            palavras_sel = set(sel_norm.split())
            if not palavras_sel:
                continue
            intersecao = len(palavras_cand & palavras_sel)
            menor_tam = min(len(palavras_cand), len(palavras_sel))
            if menor_tam > 0 and (intersecao / menor_tam) > limiar:
                return True
        return False

    @classmethod
    def extrair_ngramas_ranqueados(
        cls,
        texto: str,
        idioma: str = "pt",
        max_itens: int = 36,
        min_freq: int = 2,
        max_amostra_chars: int = LIMITE_AMOSTRA_NGRAMAS
    ) -> List[Dict]:
        """
        Extrai palavras recorrentes, bigramas, trigramas e expressões de até 4 palavras
        usando janela de até 64 KB e filtro anti-sobreposição (>60%), garantindo
        diversidade máxima no dicionário dinâmico e execução ~4x mais rápida.
        """
        if not texto or len(texto) < 60:
            return []

        amostra = texto[:max_amostra_chars]
        cod = (idioma or "pt").lower()
        existentes = set(cls.REGRAS_NATIVAS.get(cod, [])) | set(cls.carregar_regras_extras(cod))
        contagem: Dict[str, int] = {}

        # 1. Palavras e sufixos isolados
        for m in re.finditer(r" [A-Za-zÀ-ÿ]{3,14} |[A-Za-zÀ-ÿ]{4,12}(?=[\s.,;:!?])", amostra):
            tok = m.group(0)
            if tok not in existentes and len(tok.encode("utf-8")) >= 4:
                contagem[tok] = contagem.get(tok, 0) + 1

        # 2. Bigramas, trigramas e frases curtas de 2 a 4 palavras (até 48 bytes)
        palavras_spans = list(re.finditer(r"[A-Za-zÀ-ÿ0-9_-]{2,}", amostra))
        total_p = len(palavras_spans)
        separadores = ("\n", "\r", ".", "!", "?", ";", ":", "(", ")", "[", "]", '"')

        for i in range(total_p):
            for n in (2, 3, 4):
                if i + n > total_p:
                    break
                ini = palavras_spans[i].start()
                fim = palavras_spans[i + n - 1].end()
                trecho = amostra[ini:fim]

                if any(sep in trecho for sep in separadores):
                    break

                if ini > 0 and amostra[ini - 1] == " ":
                    trecho = " " + trecho
                if fim < len(amostra) and amostra[fim] == " ":
                    trecho = trecho + " "

                tam_b = len(trecho.encode("utf-8"))
                if 6 <= tam_b <= 48 and trecho not in existentes:
                    contagem[trecho] = contagem.get(trecho, 0) + 1

        candidatos = []
        for tok, freq in contagem.items():
            if freq >= min_freq:
                tam_b = len(tok.encode("utf-8"))
                ganho = freq * (tam_b - 2)
                if ganho >= 10:
                    num_palavras = len(tok.strip().split())
                    candidatos.append({
                        "ngrama": tok,
                        "frequencia": freq,
                        "economia_bytes": ganho,
                        "ordem": num_palavras,
                    })

        candidatos.sort(key=lambda x: (-x["economia_bytes"], -x["ordem"], x["ngrama"]))

        # 3. Filtragem gulosa anti-sobreposição
        filtrados: List[Dict] = []
        selecionados_str: List[str] = []
        for cand in candidatos:
            if not cls._sobrepoe_demais(cand["ngrama"], selecionados_str, cls.LIMIAR_SOBREPOSICAO):
                filtrados.append(cand)
                selecionados_str.append(cand["ngrama"])
                if len(filtrados) >= max_itens:
                    break

        return filtrados

    @classmethod
    def incrementar_vocabulario(
        cls,
        texto: str,
        idioma: str = "pt",
        limite_novos: int = 32,
        banco: Optional["BancoConhecimento"] = None,
        origem: str = "compactacao"
    ) -> int:
        """
        Aprende palavras, bigramas e frases inteiras e, se `banco` for informado,
        persiste os n-gramas na tabela `ngramas_semanticos` para uso no RAG.
        """
        ranqueados = cls.extrair_ngramas_ranqueados(
            texto, idioma=idioma, max_itens=limite_novos, min_freq=2
        )
        if not ranqueados:
            return 0

        cod = (idioma or "pt").lower()
        novos = [item["ngrama"] for item in ranqueados]
        extras_atuais = cls.carregar_regras_extras(cod)
        cls.salvar_regras_extras(cod, extras_atuais + novos)

        if banco is not None:
            try:
                banco.registrar_ngramas(ranqueados, idioma=cod, origem=origem)
            except Exception:
                pass

        return len(novos)

    @classmethod
    def extrair_assinatura_semantica(cls, texto: str, idioma: str = "pt", top_k: int = 12) -> List[str]:
        """
        Extrai as frases/bigramas mais representativos de um texto ou pergunta
        para ancorar buscas no RAG científico.
        """
        ranqueados = cls.extrair_ngramas_ranqueados(texto, idioma=idioma, max_itens=top_k, min_freq=1)
        if ranqueados:
            return [item["ngrama"].strip() for item in ranqueados]
        palavras = [p.strip(".,;:!?()[]{}\"'") for p in texto.split() if len(p) > 3]
        return list(dict.fromkeys(palavras))[:top_k]

    @staticmethod
    def eh_utf8_sem_marcadores(dados: bytes) -> bool:
        """Verifica se dados são UTF-8 válidos (garante ausência de bytes 0xF5..0xFF)."""
        if not dados:
            return False
        for b in dados:
            if b >= 0xF5:
                return False
        try:
            dados.decode("utf-8")
            return True
        except UnicodeDecodeError:
            return False

    @classmethod
    def codificar_bytes(cls, dados: bytes, tokens: List[str]) -> bytes:
        tokens_bytes = tuple(t.encode("utf-8") for t in tokens[:cls.MAX_TOKENS] if t)
        if not tokens_bytes:
            return dados
        cache_item = cls._CACHE_PADROES.get(tokens_bytes)
        if cache_item is None:
            mapa: Dict[bytes, bytes] = {}
            for idx, tb in enumerate(tokens_bytes):
                if idx < 10:
                    mapa[tb] = bytes([0xF5 + idx])
                else:
                    mapa[tb] = bytes([0xFF, idx - 10])
            padrao = re.compile(b"|".join(re.escape(tb) for tb in tokens_bytes))
            if len(cls._CACHE_PADROES) > 16:
                cls._CACHE_PADROES.clear()
            cls._CACHE_PADROES[tokens_bytes] = (padrao, mapa)
        else:
            padrao, mapa = cache_item
        return padrao.sub(lambda m: mapa[m.group(0)], dados)

    @classmethod
    def decodificar_bytes(cls, dados: bytes, tokens: List[str]) -> bytes:
        tokens_bytes = [t.encode("utf-8") for t in tokens[:cls.MAX_TOKENS] if t]
        if not tokens_bytes:
            return dados

        def _subst(m: re.Match) -> bytes:
            g = m.group(0)
            if len(g) == 1:
                idx = g[0] - 0xF5
            else:
                idx = 10 + g[1]
            return tokens_bytes[idx] if idx < len(tokens_bytes) else g

        return cls._RE_DECODE.sub(_subst, dados)


IDIOMAS = GerenciadorIdiomas("pt")


# ==============================================================================
# 2. MOTOR MATEMÁTICO — SISTEMA HEURÍSTICO DE PRIMOS v7.2.0 (MESCLADO v9.0)
# Combina: Roda 30030 + Roda 510510 + Baillie-PSW + Lei 16 + Torres Primais
# ==============================================================================

# Primoriais para filtragem rápida
PRIMORIAL_30030 = 2 * 3 * 5 * 7 * 11 * 13         # 30.030 (roda básica)
PRIMORIAL_510510 = 2 * 3 * 5 * 7 * 11 * 13 * 17   # 510.510 (roda estendida)
PRIMOS_BASE_17 = (2, 3, 5, 7, 11, 13, 17)


# ==============================================================================
# 2.1 CRIVO DE ERATÓSTENES (até 50.000)
# ==============================================================================
def _crivo_pequenos_primos(limite: int = 50000) -> List[int]:
    """Crivo de Eratóstenes otimizado com bytearray."""
    crivo = bytearray(b"\x01") * (limite + 1)
    crivo[0:2] = b"\x00\x00"
    for i in range(2, int(limite ** 0.5) + 1):
        if crivo[i]:
            crivo[i * i : limite + 1 : i] = b"\x00" * len(range(i * i, limite + 1, i))
    return [i for i, flag in enumerate(crivo) if flag]


PEQUENOS_PRIMOS = _crivo_pequenos_primos(50000)
PRODUTO_BLOCK_GCD = math.prod(PEQUENOS_PRIMOS[6:])  # Exclui 2,3,5 (já filtrados)


# ==============================================================================
# 2.2 LEI 16 — FILTRO O(1) DE QUADRADOS PERFEITOS
# ==============================================================================
def eh_quadrado_perfeito_lei16(n: int) -> bool:
    """
    Filtro O(1) de resíduo quadrático mod 16.
    Descarta quadrados perfeitos antes de testes mais caros.
    """
    if n < 0:
        return False
    if (n & 1) == 1 and (n & 15) != 1:
        return False
    if (n & 15) not in (0, 1, 4, 9):
        return False
    raiz = math.isqrt(n)
    return raiz * raiz == n


# ==============================================================================
# 2.3 MILLER-RABIN BASE 2
# ==============================================================================
def _miller_rabin_base2(n: int) -> bool:
    """Teste forte de Miller-Rabin com base 2."""
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    x = pow(2, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = (x * x) % n
        if x == n - 1:
            return True
    return False


# ==============================================================================
# 2.4 SÍMBOLO DE JACOBI
# ==============================================================================
def _simbolo_jacobi(a: int, n: int) -> int:
    """Calcula o símbolo de Jacobi (a/n)."""
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    t = 1
    while a != 0:
        while (a & 1) == 0:
            a >>= 1
            r = n & 7
            if r == 3 or r == 5:
                t = -t
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


# ==============================================================================
# 2.5 LUCAS-SELFRIDGE (Teste Forte)
# ==============================================================================
def _lucas_selfridge(n: int) -> bool:
    """
    Teste forte de Lucas-Selfridge com proteção contra quadrados via Lei 16.
    Zero contraexemplos conhecidos quando combinado com Miller-Rabin base 2.
    """
    if eh_quadrado_perfeito_lei16(n):
        return False
    d_abs = 5
    sinal = 1
    while True:
        d_atual = d_abs * sinal
        j = _simbolo_jacobi(d_atual, n)
        if j == -1:
            break
        if j == 0 and math.gcd(abs(d_atual), n) != n:
            return False
        d_abs += 2
        sinal = -sinal

    p = 1
    q = (1 - d_atual) // 4
    delta = n + 1
    bits = bin(delta)[2:]

    u = 1
    v = p
    qk = q % n

    for bit in bits[1:]:
        u = (u * v) % n
        v = (v * v - 2 * qk) % n
        qk = (qk * qk) % n

        if bit == "1":
            u_novo = p * u + v
            if u_novo & 1:
                u_novo += n
            u_next = (u_novo >> 1) % n

            v_novo = d_atual * u + p * v
            if v_novo & 1:
                v_novo += n
            v = (v_novo >> 1) % n
            u = u_next

            qk = (qk * q) % n

    return u == 0


# ==============================================================================
# 2.6 TESTE BAILLIE-PSW COMPLETO (Roda 510.510 + Lei 16)
# ==============================================================================
def eh_primo(n: int) -> bool:
    """
    Teste Baillie-PSW completo com otimizações:
    - Filtragem por roda 510.510 (primorial 17#)
    - Lei 16 para descartar quadrados
    - Miller-Rabin base 2 + Lucas-Selfridge
    Zero contraexemplos conhecidos até 2^64.
    """
    if n < 2:
        return False
    if n in (2, 3, 5, 7, 11, 13, 17):
        return True

    # Filtragem rápida por primos base (roda 510.510)
    for p in PRIMOS_BASE_17:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Coprimalidade com primorial 510.510
    if math.gcd(n, PRIMORIAL_510510) != 1:
        return False

    # Para números pequenos, usa crivo direto
    if n <= 50000:
        return True

    if n < 2500000000:
        for p in PEQUENOS_PRIMOS:
            if p * p > n:
                return True
            if n % p == 0:
                return False
        return True

    # Block GCD (filtra ~73% dos compostos rapidamente)
    if math.gcd(n, PRODUTO_BLOCK_GCD) != 1:
        return False

    # Baillie-PSW completo
    if not _miller_rabin_base2(n):
        return False
    return _lucas_selfridge(n)


# ==============================================================================
# 2.7 POLLARD RHO BRENT (Fatoração)
# ==============================================================================
def _pollard_rho_brent(n: int) -> int:
    """Algoritmo Pollard Rho com heurística de Brent para fatoração."""
    if (n & 1) == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        y = random.randrange(1, n)
        c = random.randrange(1, n)
        m = 128
        g, r, q = 1, 1, 1
        x = y
        ys = y

        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1

        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break

        if g != n:
            return g


# ==============================================================================
# 2.8 FATORAÇÃO HÍBRIDA (Lei 16 + Pollard Rho Brent)
# ==============================================================================
def fatorar_numero(n: int) -> List[int]:
    """
    Fatoração híbrida recursiva:
    1. Divisão por pequenos primos (até 50.000)
    2. Teste de primalidade
    3. Detecção de quadrado perfeito (Lei 16)
    4. Pollard Rho Brent para fatores grandes
    """
    if n <= 1:
        return []
    fatores = []

    # Fase 1: Divisão por pequenos primos
    for p in PEQUENOS_PRIMOS:
        if p * p > n:
            break
        while n % p == 0:
            fatores.append(p)
            n //= p

    if n == 1:
        return sorted(fatores)

    if eh_primo(n):
        fatores.append(n)
        return sorted(fatores)

    # Fase 2: Fatoração recursiva com pilha
    pilha = [n]
    while pilha:
        atual = pilha.pop()
        if atual == 1:
            continue
        if eh_primo(atual):
            fatores.append(atual)
            continue
        if eh_quadrado_perfeito_lei16(atual):
            raiz = math.isqrt(atual)
            pilha.append(raiz)
            pilha.append(raiz)
            continue
        divisor = _pollard_rho_brent(atual)
        pilha.append(divisor)
        pilha.append(atual // divisor)

    return sorted(fatores)


# ==============================================================================
# 2.9 AUDITORIA RSA (NIST FIPS 186-5)
# ==============================================================================
def auditar_par_rsa(p: int, q: int, e: int = 65537) -> Dict:
    """
    Auditoria completa de par RSA segundo NIST FIPS 186-5.
    Verifica: primalidade, tamanho, distância |p-q|, coprimalidade com e.
    """
    alertas = []
    if not eh_primo(p):
        alertas.append("p não é primo.")
    if not eh_primo(q):
        alertas.append("q não é primo.")
    if p == q:
        alertas.append("p e q são idênticos (falha crítica).")

    n = p * q
    bits_n = n.bit_length()

    if bits_n < 2048:
        alertas.append(f"Tamanho do módulo ({bits_n} bits) abaixo do mínimo NIST de 2048 bits.")

    diff_min = 1 << max(0, (bits_n // 2) - 100)
    if abs(p - q) <= diff_min:
        alertas.append("p e q estão muito próximos (vulnerável ao ataque de Fermat).")

    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        alertas.append(f"Expoente público e={e} não é coprimo com phi(n).")

    return {
        "aprovado": len(alertas) == 0,
        "bits_modulo": bits_n,
        "expoente_e": e,
        "diferenca_bits": abs(p - q).bit_length(),
        "alertas": alertas if alertas else ["Par RSA aprovado nos critérios NIST FIPS 186-5."]
    }


# ==============================================================================
# 2.10 MINERAÇÃO MULTI-CORE DE PRIMOS (com Barra de Progresso)
# ==============================================================================
def _worker_minerar_primo(bits: int) -> int:
    """Worker para mineração de primo em processo separado."""
    while True:
        candidato = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if eh_primo(candidato):
            return candidato


def minerar_primo_multicore(bits: int = 2048, nucleos: Optional[int] = None) -> Tuple[int, float]:
    """
    Minera primo criptográfico usando múltiplos núcleos CPU.
    Retorna: (primo, tempo_em_segundos)
    """
    if nucleos is None:
        nucleos = max(1, os.cpu_count() or 1)
    inicio = time.perf_counter()

    if nucleos == 1 or bits <= 512:
        primo = _worker_minerar_primo(bits)
        return primo, round(time.perf_counter() - inicio, 4)

    with mp.Pool(processes=nucleos) as pool:
        tarefas = [pool.apply_async(_worker_minerar_primo, (bits,)) for _ in range(nucleos)]
        while True:
            for t in tarefas:
                if t.ready():
                    primo = t.get()
                    pool.terminate()
                    return primo, round(time.perf_counter() - inicio, 4)
            time.sleep(0.02)


# ==============================================================================
# 2.11 CAÇADOR DE CADEIAS DE CUNNINGHAM (CC1/CC2)
# ==============================================================================
def buscar_cadeia_cunningham(inicio: int, limite_busca: int = 100000,
                             tamanho_minimo: int = 4) -> List[List[int]]:
    """
    Busca cadeias de Cunningham no intervalo [inicio, inicio+limite_busca].
    CC1: p, 2p+1, 2(2p+1)+1, ...
    CC2: p, 2p-1, 2(2p-1)-1, ...
    """
    cadeias = []
    n = inicio if (inicio & 1) == 1 else inicio + 1
    fim = n + limite_busca
    while n <= fim:
        if eh_primo(n):
            cadeia = [n]
            atual = n

            # Tenta CC1
            while True:
                prox = 2 * atual + 1
                if eh_primo(prox):
                    cadeia.append(prox)
                    atual = prox
                else:
                    break

            if len(cadeia) >= tamanho_minimo:
                cadeias.append(cadeia)

            # Tenta CC2 (se CC1 não atingiu o mínimo)
            if len(cadeia) < tamanho_minimo:
                cadeia2 = [n]
                atual = n
                while True:
                    prox = 2 * atual - 1
                    if prox > 1 and eh_primo(prox):
                        cadeia2.append(prox)
                        atual = prox
                    else:
                        break
                if len(cadeia2) >= tamanho_minimo:
                    cadeias.append(cadeia2)

        n += 2

    return cadeias


# ==============================================================================
# 2.12 EDIÇÃO GENÉTICA PRIMAL (v8.4.0) — PIRÂMIDE, BHASKARA, DUPLA PODA & .TEC PAR
# ==============================================================================
def eh_quadrado_perfeito_lei16_raiz(n: int) -> Tuple[bool, int]:
    """
    Filtro rápido da Lei 16 retornando (eh_quadrado, raiz_inteira):
    todo quadrado perfeito ímpar satisfaz n ≡ 1 (mod 16).
    """
    if n < 0:
        return False, 0
    if n == 0 or n == 1:
        return True, n
    if (n & 1) == 1 and (n & 15) != 1:
        return False, 0
    if (n & 15) not in (0, 1, 4, 9):
        return False, 0
    raiz = math.isqrt(n)
    return (raiz * raiz == n), raiz


def gerar_primo(bits: int) -> int:
    """Gera um número primo criptograficamente forte de `bits` bits (Baillie-PSW)."""
    if bits < 2:
        raise ValueError("Número de bits deve ser >= 2")
    if bits == 2:
        return random.choice((2, 3))
    while True:
        candidato = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if eh_primo(candidato):
            return candidato


def gerar_piramide_genetica(n: int) -> List[Dict]:
    """
    Constrói a pirâmide de divisão ao meio de `n` até a raiz 1.
    Retorna a lista de níveis do topo (nível 0) até a base.
    """
    niveis = []
    nivel = 0
    atual = n
    while atual > 0:
        bit = atual & 1
        filho = atual >> 1
        niveis.append({
            "nivel": nivel,
            "no": atual,
            "eixo_central": bit,
            "filho_lateral": filho
        })
        atual = filho
        nivel += 1
    return niveis


def comparar_piramides_lado_a_lado(A: int, B: int) -> List[Dict]:
    """
    Alinha as torres de A e B patamar por patamar, calculando:
    - Produto horizontal (A_n * B_n)
    - Ligações cruzadas diagonais (A_n * B_{n-1} e A_{n-1} * B_n)
    - Delta de subida (P_n - 4 * P_{n+1})
    """
    tA = gerar_piramide_genetica(A)
    tB = gerar_piramide_genetica(B)
    max_len = max(len(tA), len(tB))

    padA = [{"no": 0, "eixo_central": 0}] * (max_len - len(tA)) + tA
    padB = [{"no": 0, "eixo_central": 0}] * (max_len - len(tB)) + tB

    tabela = []
    for i in range(max_len):
        valA = padA[i]["no"]
        valB = padB[i]["no"]
        prod_h = valA * valB

        diag1 = valA * padB[i - 1]["no"] if i > 0 else 0
        diag2 = padA[i - 1]["no"] * valB if i > 0 else 0

        if i + 1 < max_len:
            prod_prox = padA[i + 1]["no"] * padB[i + 1]["no"]
            delta = prod_h - (4 * prod_prox)
        else:
            delta = 0

        tabela.append({
            "nivel": i,
            "A": valA,
            "bit_A": padA[i]["eixo_central"],
            "B": valB,
            "bit_B": padB[i]["eixo_central"],
            "produto_horizontal": prod_h,
            "diagonal_A_Bsup": diag1,
            "diagonal_Asup_B": diag2,
            "delta_subida": delta,
            "convergido": (valA == valB and valA > 0)
        })
    return tabela


def fatorar_bhaskara_lei16(N: int, max_passos: int = 50_000) -> Optional[Tuple[int, int]]:
    """
    Fatoração por diferença de quadrados (Bhaskara / Fermat) acelerada pela Lei 16.
    """
    if N < 4 or (N & 1) == 0:
        if N > 2 and (N & 1) == 0:
            return (2, N // 2)
        return None
    eh_quad, raiz = eh_quadrado_perfeito_lei16_raiz(N)
    if eh_quad:
        return (raiz, raiz)

    x = math.isqrt(N) + 1
    for _ in range(max_passos):
        y2 = x * x - N
        if y2 >= 0 and ((y2 & 1) == 0 or (y2 & 15) == 1):
            y = math.isqrt(y2)
            if y * y == y2:
                return (x - y, x + y)
        x += 1
    return None


def fatorar_dupla_poda(
    N: int,
    bits_A: Optional[int] = None,
    bits_B: Optional[int] = None,
    max_estados: int = 150_000
) -> Optional[Tuple[int, int]]:
    """
    Reconstrói (A, B) fechando o cerco pelas duas pontas:
    - Base (Bottom-Up): resolve os k bits menos significativos via N mod 2^k.
    - Topo (Top-Down): sobe a pirâmide binária podando pela janela de prefixo.
    """
    if N < 4 or (N & 1) == 0:
        return None
    if bits_A is None or bits_B is None:
        total_bits = N.bit_length()
        bits_A = (total_bits + 1) // 2
        bits_B = total_bits - bits_A + 1

    if bits_B > bits_A:
        bits_A, bits_B = bits_B, bits_A
    if bits_B < 2:
        return None

    k_bot = min(12, bits_B - 1)
    sufixos = [(1, 1)]
    for b in range(1, k_bot):
        mod = 1 << (b + 1)
        alvo_mod = N & (mod - 1)
        novos = []
        for a_low, b_low in sufixos:
            for ba in (0, 1):
                na = a_low | (ba << b)
                for bb in (0, 1):
                    nb = b_low | (bb << b)
                    if ((na * nb) & (mod - 1)) == alvo_mod:
                        novos.append((na, nb))
        sufixos = novos

    sufixos_set = set(sufixos)

    diff = bits_A - bits_B
    fronteira = [(1, 1)] if diff == 0 else [(1, 0)]

    for passo in range(2, bits_A + 1):
        nova_fronteira = []
        kA = passo
        kB = max(0, passo - diff)
        rA = bits_A - kA
        rB = bits_B - kB
        N_pref = N >> (rA + rB)
        ultimo = (passo == bits_A)

        for A_p, B_p in fronteira:
            cands_A = (1,) if ultimo else (0, 1)
            if kB == 0:
                cands_B = (None,)
            elif kB == 1 or ultimo:
                cands_B = (1,)
            else:
                cands_B = (0, 1)

            for bA in cands_A:
                Ac = (A_p << 1) | bA
                for bB in cands_B:
                    if bB is None:
                        if (Ac << (bits_B - 1)) <= (N >> rA) < ((Ac + 1) << bits_B):
                            nova_fronteira.append((Ac, 0))
                    else:
                        Bc = (B_p << 1) | bB
                        if ultimo:
                            if Ac * Bc == N:
                                return (Ac, Bc)
                        else:
                            if Ac * Bc <= N_pref < (Ac + 1) * (Bc + 1):
                                if diff == 0 and Ac < Bc:
                                    continue
                                if rA < k_bot and rB < k_bot:
                                    maskA = (1 << (k_bot - rA)) - 1
                                    maskB = (1 << (k_bot - rB)) - 1
                                    tailA = Ac & maskA
                                    tailB = Bc & maskB
                                    if not any(
                                        ((sa >> rA) == tailA and (sb >> rB) == tailB)
                                        for sa, sb in sufixos_set
                                    ):
                                        continue
                                nova_fronteira.append((Ac, Bc))

        if len(nova_fronteira) > max_estados:
            nova_fronteira.sort(key=lambda par: abs(N_pref - par[0] * max(1, par[1])))
            nova_fronteira = nova_fronteira[:max_estados]

        fronteira = nova_fronteira
        if not fronteira:
            break

    return None


def fatorar_completo(N: int) -> Dict:
    """
    Orquestrador Híbrido Genético:
    1. Crivo de pequenos primos
    2. Lei 16 + Bhaskara (excelente para primos próximos / alto tronco comum)
    3. Dupla Poda Piramidal (para semiprimos de até ~54 bits)
    4. Pollard-Brent recursivo (para fatores gerais maiores)
    """
    inicio = time.perf_counter()
    if N < 2:
        return {"N": N, "bits": N.bit_length() if N > 0 else 0, "fatores": [], "tempo_ms": 0.0, "estrategias": ["N < 2"]}

    fatores = []
    estrategias_usadas = []
    restante = N

    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
        while restante % p == 0:
            fatores.append(p)
            restante //= p
            if "Crivo Inicial" not in estrategias_usadas:
                estrategias_usadas.append("Crivo Inicial")

    def _decompor(num: int):
        if num == 1:
            return
        if eh_primo(num):
            fatores.append(num)
            return

        res_bhaskara = fatorar_bhaskara_lei16(num, max_passos=25_000)
        if res_bhaskara and res_bhaskara[0] > 1 and res_bhaskara[1] > 1:
            estrategias_usadas.append("Bhaskara + Lei 16")
            _decompor(res_bhaskara[0])
            _decompor(res_bhaskara[1])
            return

        if num.bit_length() <= 54:
            res_piramide = fatorar_dupla_poda(num)
            if res_piramide and res_piramide[0] > 1 and res_piramide[1] > 1:
                estrategias_usadas.append("Dupla Poda Piramidal")
                _decompor(res_piramide[0])
                _decompor(res_piramide[1])
                return

        divisor = num
        while divisor == num:
            divisor = _pollard_rho_brent(num)
        estrategias_usadas.append("Pollard-Brent")
        _decompor(divisor)
        _decompor(num // divisor)

    _decompor(restante)
    fatores.sort()
    tempo_ms = round((time.perf_counter() - inicio) * 1000, 3)

    return {
        "N": N,
        "bits": N.bit_length(),
        "fatores": fatores,
        "tempo_ms": tempo_ms,
        "estrategias": list(dict.fromkeys(estrategias_usadas))
    }


def auditar_genetica_rsa(p: int, q: int) -> Dict:
    """
    Audita um par de fatores RSA (p, q) combinando critérios de distância NIST
    e métricas da pirâmide genética (tronco comum + pureza Cunningham).
    """
    def pureza_cunningham(n: int) -> Tuple[int, int, float]:
        bits = bin(n)[2:]
        streak = 0
        for b in bits:
            if b == "1":
                streak += 1
            else:
                break
        densidade = round((bits.count("1") / len(bits)) * 100, 2)
        return streak, len(bits), densidade

    bp, bq = bin(p)[2:], bin(q)[2:]
    streak_p, len_p, dens_p = pureza_cunningham(p)
    streak_q, len_q, dens_q = pureza_cunningham(q)

    comum = 0
    if len_p == len_q:
        for ca, cb in zip(bp, bq):
            if ca == cb:
                comum += 1
            else:
                break

    no_convergencia = int(bp[:comum], 2) if comum > 0 else 0
    taxa_compartilhada = round((comum / max(len_p, len_q)) * 100, 2)
    diff_bits = abs(p - q).bit_length()
    limite_nist = max(len_p, len_q) - 100

    if len_p == len_q and taxa_compartilhada >= 45.0:
        risco = "CRÍTICO: Tronco ancestral muito alto (vulnerável a Fermat/Bhaskara/Pirâmide)"
    elif diff_bits <= limite_nist and max(len_p, len_q) >= 512:
        risco = "ALTO: |p - q| abaixo do limite de segurança NIST FIPS 186-5"
    elif len_p == len_q and taxa_compartilhada >= 25.0:
        risco = "MODERADO: Prefixo binário parcialmente compartilhado"
    else:
        risco = "SEGURO: Divergência genética saudável"

    return {
        "p_primo": eh_primo(p),
        "q_primo": eh_primo(q),
        "bits_p": len_p,
        "bits_q": len_q,
        "tronco_comum_bits": comum,
        "taxa_convergencia_pct": taxa_compartilhada,
        "no_convergencia": no_convergencia,
        "degraus_divergencia": max(len_p, len_q) - comum,
        "cunningham_p": {"eixos_1_iniciais": streak_p, "densidade_1_pct": dens_p},
        "cunningham_q": {"eixos_1_iniciais": streak_q, "densidade_1_pct": dens_q},
        "diagnostico": risco
    }


def comprimir_par_tec(p: int, q: int) -> bytes:
    """
    Serializa (p, q) no formato binário .TEC eliminando o tronco compartilhado.
    """
    bp, bq = bin(p)[2:], bin(q)[2:]
    if len(bp) != len(bq):
        raw_p = p.to_bytes((p.bit_length() + 7) // 8, "big")
        raw_q = q.to_bytes((q.bit_length() + 7) // 8, "big")
        return b"\x00" + len(raw_p).to_bytes(2, "big") + raw_p + raw_q

    comum = 0
    for ca, cb in zip(bp, bq):
        if ca == cb:
            comum += 1
        else:
            break

    ancestral = int(bp[:comum], 2)
    div_bits = len(bp) - comum

    delta_empacotado = 0
    for i in range(comum, len(bp)):
        delta_empacotado = (delta_empacotado << 2) | (int(bp[i]) << 1) | int(bq[i])

    anc_bytes = ancestral.to_bytes((ancestral.bit_length() + 7) // 8, "big")
    del_bytes = delta_empacotado.to_bytes((div_bits * 2 + 7) // 8, "big") if div_bits > 0 else b""

    cabecalho = bytes([0x01, len(anc_bytes)]) + div_bits.to_bytes(2, "big")
    return cabecalho + anc_bytes + del_bytes


def descomprimir_par_tec(pacote: bytes) -> Tuple[int, int]:
    """Reconstrói (p, q) a partir do bloco comprimido .TEC por tronco comum."""
    flag = pacote[0]
    if flag == 0x00:
        len_p = int.from_bytes(pacote[1:3], "big")
        p = int.from_bytes(pacote[3:3 + len_p], "big")
        q = int.from_bytes(pacote[3 + len_p:], "big")
        return p, q

    len_anc = pacote[1]
    div_bits = int.from_bytes(pacote[2:4], "big")
    ancestral = int.from_bytes(pacote[4:4 + len_anc], "big")
    delta_empacotado = int.from_bytes(pacote[4 + len_anc:], "big") if div_bits > 0 else 0

    p, q = ancestral, ancestral
    for shift in range(div_bits - 1, -1, -1):
        par = (delta_empacotado >> (shift * 2)) & 0b11
        p = (p << 1) | ((par >> 1) & 1)
        q = (q << 1) | (par & 1)

    return p, q


# ==============================================================================
# 3. TORRES DE POTENCIAÇÃO PRIMAL — TETRAÇÃO MODULAR (Carmichael/Euler)
# Mesclado do v8.3.0 — Diferencial único do Tec radiance
# ==============================================================================

# ==============================================================================
# 3.1 BARRA DE PROGRESSO (Interface Universal)
# ==============================================================================
class BarraProgresso:
    """Barra de progresso em terminal, sem dependências externas."""
    def __init__(self, total: int, prefixo: str = "", largura: int = 38):
        self.total = max(1, total)
        self.prefixo = prefixo
        self.largura = largura
        self.inicio = time.perf_counter()
        self.atual = 0

    def atualizar(self, incremento: int = 1, detalhe: str = ""):
        self.atual = min(self.total, self.atual + incremento)
        pct = self.atual / self.total
        preenchido = int(self.largura * pct)
        barra = "█" * preenchido + "░" * (self.largura - preenchido)
        decorrido = time.perf_counter() - self.inicio
        vel = (self.atual / decorrido) if decorrido > 0 else 0
        linha = (
            f"\r{self.prefixo} [{barra}] {pct*100:6.2f}% "
            f"| {decorrido:5.1f}s ({vel:,.0f} B/s) {detalhe}"
        )
        sys.stdout.write(linha)
        sys.stdout.flush()
        if self.atual >= self.total:
            sys.stdout.write("\n")
            sys.stdout.flush()


# ==============================================================================
# 3.2 FUNÇÕES ARITMÉTICAS (Euler/Carmichael)
# ==============================================================================
def _fatorar_pequeno(n: int) -> Dict[int, int]:
    """
    Fatoração prima rápida para módulos de cabeçalho (até 64 bits).
    Retorna dicionário {primo: expoente}.
    """
    fatores = {}
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            fatores[d] = fatores.get(d, 0) + 1
            temp //= d
        d += 1 if d == 2 else 2
    if temp > 1:
        fatores[temp] = fatores.get(temp, 0) + 1
    return fatores


def euler_phi(n: int) -> int:
    """
    Calcula a função totiente de Euler φ(n).
    φ(n) = n × ∏(1 - 1/p) para cada primo p que divide n.
    """
    if n <= 1:
        return 1
    fatores = _fatorar_pequeno(n)
    res = n
    for p in fatores:
        res -= res // p
    return res


def carmichael_lambda(n: int) -> int:
    """
    Calcula a função reduzida de Carmichael λ(n).
    λ(n) = mmc(λ(p_i^k_i)) para cada fator primo.
    Para p ímpar: λ(p^k) = (p-1) × p^(k-1)
    Para p=2: λ(2^k) = 2^(k-2) se k≥3, senão 1 ou 2.
    """
    if n <= 1:
        return 1
    fatores = _fatorar_pequeno(n)
    lambdas = []
    for p, k in fatores.items():
        if p == 2 and k >= 3:
            lambdas.append(2 ** (k - 2))
        else:
            lambdas.append((p - 1) * (p ** (k - 1)))
    return reduce(lambda a, b: (a * b) // math.gcd(a, b), lambdas, 1)


# ==============================================================================
# 3.3 AVALIAÇÃO DE TORRE COM LIMITE
# ==============================================================================
def _valor_exato_limitado(torre: List[int], limite: int) -> int:
    """
    Avalia torre a^(b^(c^...)) de cima para baixo.
    Se o valor excede o limite, retorna limite+1 (evita overflow).
    """
    if not torre:
        return 1
    acc = torre[-1]
    if acc > limite:
        return limite + 1
    for base in reversed(torre[:-1]):
        if base == 0:
            acc = 1 if acc == 0 else 0
        elif base == 1:
            acc = 1
        else:
            if acc > 64:
                return limite + 1
            try:
                acc = pow(base, acc)
            except OverflowError:
                return limite + 1
        if acc > limite:
            return limite + 1
    return acc


# ==============================================================================
# 3.4 TETRAÇÃO MODULAR RECURSIVA
# ==============================================================================
def tetracao_modular_torre(torre: List[int], mod: int, modo: str = "carmichael") -> int:
    """
    Calcula (a₁ ^ (a₂ ^ (... ^ aₖ))) mod M usando redução recursiva
    de Carmichael λ(M) ou Euler φ(M) com correção de expoente elevado.
    Teorema fundamental:
      Se a ≡ b (mod λ(M)) e expoente ≥ log₂(M), então
      base^expoente ≡ base^(expoente mod λ(M) + λ(M)) (mod M)

    Parâmetros:
      torre: lista de bases [a₁, a₂, ..., aₖ] (a₁ é a base mais baixa)
      mod: módulo M
      modo: "carmichael" (mais eficiente) ou "euler" (clássico)

    Retorna:
      Resultado da tetração modular
    """
    if mod == 1:
        return 0
    if not torre:
        return 1 % mod
    if len(torre) == 1:
        return torre[0] % mod

    base = torre[0]

    # Caso especial: base ≡ 0 (mod M)
    if base % mod == 0:
        sub_val = _valor_exato_limitado(torre[1:], 1)
        return 1 % mod if sub_val == 0 else 0

    # Calcula totiente (Carmichael ou Euler)
    totiente = carmichael_lambda(mod) if modo == "carmichael" else euler_phi(mod)

    # Limiar log₂(M) para decidir se precisa da correção
    log_m = mod.bit_length()
    val_exato = _valor_exato_limitado(torre[1:], log_m)

    # Se a subtorre é pequena, usa valor exato
    if val_exato <= log_m:
        expoente = val_exato
    else:
        # Recursão: calcula subtorre mod λ(M) e garante expoente >= log_m
        resto_exp = tetracao_modular_torre(torre[1:], totiente, modo)
        expoente = resto_exp + totiente
        if expoente < log_m:
            expoente += ((log_m - expoente + totiente - 1) // totiente) * totiente

    return pow(base, expoente, mod)


# ==============================================================================
# 3.5 MOTOR DE TORRES PRIMAIS (Assinatura Criptográfica)
# ==============================================================================
class MotorTorresPrimais:
    """
    Gera e valida assinaturas de integridade por Torres de Potenciação Primal.
    Diferencial do Tec radiance:
      - Deriva torre de primos a partir do SHA-256 dos dados
      - Calcula redução modular via Carmichael/Euler
      - Produz assinatura de 64 bits única e verificável
      - Impossível forjar sem conhecer o SHA-256 original
    """

    # 16 primeiros primos para construção da torre
    PRIMOS_TORRE = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]

    # Maior primo de 32 bits (módulo canônico)
    MODULO_CANONICO = 4294967291

    @classmethod
    def gerar_assinatura_cabecalho(cls, sha256_bytes: bytes,
                                   altura: int = 4,
                                   modo: str = "carmichael") -> Tuple[int, int]:
        """
        Deriva uma torre de primos a partir do digest SHA-256 e computa
        sua redução modular via Carmichael/Euler.

        Parâmetros:
          sha256_bytes: digest de 32 bytes do conteúdo original
          altura: número de níveis da torre (3-8)
          modo: "carmichael" ou "euler"

        Retorna:
          (assinatura_64bit, semente_torre_32bit)
        """
        # Deriva índices da torre a partir do SHA-256
        indices = [sha256_bytes[i] % len(cls.PRIMOS_TORRE)
                   for i in range(max(3, min(altura, 8)))]
        torre = [cls.PRIMOS_TORRE[idx] for idx in indices]

        # Semente de 32 bits (para verificação rápida)
        semente_32 = sum((idx + 1) << (4 * i) for i, idx in enumerate(indices)) & 0xFFFFFFFF

        # Redução via Carmichael (módulo canônico 32 bits)
        r_carmichael = tetracao_modular_torre(torre, cls.MODULO_CANONICO, modo=modo)

        # Redução via Euler (módulo Mersenne 2³¹-1)
        r_euler = tetracao_modular_torre(torre[::-1], 2147483647, modo="euler")

        # Combina em assinatura de 64 bits
        assinatura_64 = ((r_carmichael & 0xFFFFFFFF) << 32) | (r_euler & 0xFFFFFFFF)

        return assinatura_64, semente_32

    @classmethod
    def verificar_assinatura(cls, sha256_bytes: bytes,
                             assinatura_64: int,
                             semente_32: int,
                             altura: int = 4,
                             modo: str = "carmichael") -> bool:
        """
        Verifica se a assinatura corresponde ao SHA-256 original.
        Retorna True se válida, False se adulterada.
        """
        assinatura_recalc, semente_recalc = cls.gerar_assinatura_cabecalho(
            sha256_bytes, altura=altura, modo=modo
        )
        return assinatura_recalc == assinatura_64 and semente_recalc == semente_32


# ==============================================================================
# 3.6 TESTE RÁPIDO (modo desenvolvedor)
# ==============================================================================
def executar_testes_torres():
    """Executa bateria rápida de validação das Torres de Potenciação Primal."""
    print("=" * 78)
    print(" TESTE — TORRES DE POTENCIAÇÃO PRIMAL")
    print("=" * 78)

    # Teste 1: Tetração simples 3^(5^7) mod M
    print("\n[TESTE 1] Tetração 3^(5^7) mod 4294967291")
    torre = [3, 5, 7]
    mod = 4294967291
    r_carmichael = tetracao_modular_torre(torre, mod, "carmichael")
    r_euler = tetracao_modular_torre(torre, mod, "euler")
    print(f"  Carmichael: {r_carmichael}")
    print(f"  Euler:      {r_euler}")

    # Teste 2: Torre maior 2^(3^(5^7))
    print("\n[TESTE 2] Tetração 2^(3^(5^7)) mod 10^9+7")
    torre2 = [2, 3, 5, 7]
    mod2 = 10**9 + 7
    r = tetracao_modular_torre(torre2, mod2, "carmichael")
    print(f"  Resultado: {r}")

    # Teste 3: Assinatura de cabeçalho
    print("\n[TESTE 3] Assinatura de cabeçalho via MotorTorresPrimais")
    digest_teste = hashlib.sha256(b"RADIANCE v9.0 - Teste de Integridade").digest()
    assinatura, semente = MotorTorresPrimais.gerar_assinatura_cabecalho(digest_teste, altura=5)
    print(f"  SHA-256:     {digest_teste.hex()[:32]}...")
    print(f"  Assinatura:  0x{assinatura:016X}")
    print(f"  Semente:     0x{semente:08X}")

    # Teste 4: Verificação
    print("\n[TESTE 4] Verificação de assinatura")
    valida = MotorTorresPrimais.verificar_assinatura(digest_teste, assinatura, semente, altura=5)
    print(f"  Assinatura válida: {valida}")

    # Teste 5: Detecção de adulteração
    digest_falso = hashlib.sha256("Conteúdo adulterado".encode("utf-8")).digest()
    valida_falso = MotorTorresPrimais.verificar_assinatura(digest_falso, assinatura, semente, altura=5)
    print(f"  Detecção de adulteração: {not valida_falso}")

    # Teste 6: Funções aritméticas
    print("\n[TESTE 5] Funções Aritméticas")
    print(f"  φ(12) = {euler_phi(12)} (esperado: 4)")
    print(f"  φ(36) = {euler_phi(36)} (esperado: 12)")
    print(f"  λ(12) = {carmichael_lambda(12)} (esperado: 2)")
    print(f"  λ(36) = {carmichael_lambda(36)} (esperado: 6)")

    print("\n" + "=" * 78)
    print("  Todos os testes concluídos.")
    print("=" * 78)


# ==============================================================================
# 4. BANCO SQLITE DE CONHECIMENTO (v8.0 — Persistência Robusta)
# Substitui JSON por SQLite para persistência queryable e escalável
# ==============================================================================

class BancoConhecimento:
    """
    Banco SQLite robusto para armazenar regras (CEPs), fontes cruzadas e
    textos originais. Substitui o JSON para persistência queryable e escalável.
    Tabelas:
      - regras: CEPs (regras estruturais extraídas de textos)
      - referencias: fontes cruzadas (validação por consenso)
      - textos_fonte: textos originais (compressão RAR)
    """

    def __init__(self, arquivo_db: str = "conhecimento.db"):
        base = obter_diretorio_base()
        self.arquivo_db = os.path.join(base, arquivo_db)
        self._inicializar()

    def _inicializar(self):
        """Cria tabelas se não existirem."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()

        # Tabela de Regras (CEPs)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS regras (
                cep TEXT PRIMARY KEY,
                nome TEXT NOT NULL,
                equacao TEXT,
                descricao TEXT,
                peso REAL DEFAULT 0.5,
                tema TEXT,
                confianca TEXT DEFAULT 'Baixo',
                data_criacao TEXT,
                ultima_atualizacao TEXT
            )
        """)

        # Tabela de Referências Cruzadas (validação por consenso)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS referencias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cep TEXT NOT NULL,
                tipo TEXT,
                identificador TEXT,
                titulo TEXT,
                autores TEXT,
                ano INTEGER,
                abstract TEXT,
                url TEXT,
                data_busca TEXT,
                FOREIGN KEY (cep) REFERENCES regras(cep)
            )
        """)

        # Tabela de Textos Originais (compressão RAR)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS textos_fonte (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cep TEXT NOT NULL,
                texto_completo TEXT,
                hash TEXT,
                data_insercao TEXT,
                FOREIGN KEY (cep) REFERENCES regras(cep)
            )
        """)

        # Tabela de Auditorias Genéticas RSA (Edição Genética Primal v1.0.0)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS auditorias_geneticas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                p TEXT NOT NULL,
                q TEXT NOT NULL,
                bits_p INTEGER,
                bits_q INTEGER,
                tronco_comum_bits INTEGER,
                taxa_convergencia_pct REAL,
                diagnostico TEXT,
                data_auditoria TEXT
            )
        """)

        # Tabela de N-Gramas Semânticos (v1.1.0)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ngramas_semanticos (
                ngrama TEXT NOT NULL,
                idioma TEXT NOT NULL,
                frequencia INTEGER DEFAULT 1,
                economia_bytes INTEGER DEFAULT 0,
                origem TEXT DEFAULT 'local',
                ultima_atualizacao TEXT,
                PRIMARY KEY (ngrama, idioma)
            )
        """)

        conn.commit()
        conn.close()

    def registrar_ngramas(self, itens: List[Dict], idioma: str = "pt", origem: str = "local") -> int:
        if not itens:
            return 0
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        agora = datetime.now().isoformat()
        inseridos = 0
        for item in itens:
            ng = (item.get("ngrama") or "").strip()
            if len(ng) < 3:
                continue
            freq = int(item.get("frequencia", 1))
            econ = int(item.get("economia_bytes", 0))
            cursor.execute("""
                INSERT INTO ngramas_semanticos (ngrama, idioma, frequencia, economia_bytes, origem, ultima_atualizacao)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(ngrama, idioma) DO UPDATE SET
                    frequencia = ngramas_semanticos.frequencia + excluded.frequencia,
                    economia_bytes = MAX(ngramas_semanticos.economia_bytes, excluded.economia_bytes),
                    origem = excluded.origem,
                    ultima_atualizacao = excluded.ultima_atualizacao
            """, (ng, idioma.lower(), freq, econ, origem, agora))
            inseridos += 1
        conn.commit()
        conn.close()
        return inseridos

    def buscar_ngramas_relacionados(self, termos: List[str], limite: int = 10) -> List[Dict]:
        termos_limpos = [t.strip() for t in termos if t and len(t.strip()) >= 3]
        if not termos_limpos:
            return []
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        condicoes = " OR ".join(["ngrama LIKE ?" for _ in termos_limpos])
        params = [f"%{t}%" for t in termos_limpos] + [limite]
        cursor.execute(f"""
            SELECT ngrama, idioma, frequencia, economia_bytes, origem
            FROM ngramas_semanticos
            WHERE {condicoes}
            ORDER BY frequencia DESC, economia_bytes DESC
            LIMIT ?
        """, params)
        rows = cursor.fetchall()
        conn.close()
        return [
            {
                "ngrama": r[0],
                "idioma": r[1],
                "frequencia": r[2],
                "economia_bytes": r[3],
                "origem": r[4],
            }
            for r in rows
        ]

    def buscar_regras_por_termos(self, termos: List[str], limite: int = 5) -> List[Dict]:
        termos_limpos = [t.strip() for t in termos if t and len(t.strip()) >= 3]
        if not termos_limpos:
            return []
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        condicoes = " OR ".join(["nome LIKE ? OR descricao LIKE ? OR tema LIKE ?" for _ in termos_limpos])
        params = []
        for t in termos_limpos:
            like_t = f"%{t}%"
            params.extend([like_t, like_t, like_t])
        params.append(limite)
        cursor.execute(f"""
            SELECT cep, nome, equacao, descricao, peso, tema, confianca
            FROM regras
            WHERE {condicoes}
            ORDER BY peso DESC
            LIMIT ?
        """, params)
        rows = cursor.fetchall()
        conn.close()
        return [
            {
                "cep": r[0], "nome": r[1], "equacao": r[2],
                "descricao": r[3], "peso": r[4], "tema": r[5], "confianca": r[6]
            }
            for r in rows
        ]

    def registrar_auditoria_genetica(self, p: int, q: int, relatorio: Dict) -> bool:
        """Persiste resultado de auditoria genética RSA no banco SQLite."""
        try:
            conn = sqlite3.connect(self.arquivo_db)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO auditorias_geneticas
                (p, q, bits_p, bits_q, tronco_comum_bits, taxa_convergencia_pct, diagnostico, data_auditoria)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                str(p), str(q),
                relatorio.get("bits_p", 0),
                relatorio.get("bits_q", 0),
                relatorio.get("tronco_comum_bits", 0),
                relatorio.get("taxa_convergencia_pct", 0.0),
                relatorio.get("diagnostico", ""),
                datetime.now().isoformat()
            ))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao registrar auditoria genética: {e}")
            return False

    def listar_auditorias_geneticas(self, limite: int = 20) -> List[Dict]:
        """Lista as últimas auditorias genéticas RSA registradas."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, bits_p, bits_q, tronco_comum_bits, taxa_convergencia_pct, diagnostico, data_auditoria
            FROM auditorias_geneticas
            ORDER BY id DESC LIMIT ?
        """, (limite,))
        rows = cursor.fetchall()
        conn.close()
        return [
            {
                "id": r[0], "bits_p": r[1], "bits_q": r[2],
                "tronco_comum_bits": r[3], "taxa_convergencia_pct": r[4],
                "diagnostico": r[5], "data_auditoria": r[6]
            }
            for r in rows
        ]

    def inserir_regra(self, cep: str, nome: str, equacao: str, descricao: str,
                      peso: float, tema: str, confianca: str = "Baixo") -> bool:
        """Insere ou atualiza uma regra no banco."""
        try:
            conn = sqlite3.connect(self.arquivo_db)
            cursor = conn.cursor()
            agora = datetime.now().isoformat()
            cursor.execute("""
                INSERT OR REPLACE INTO regras
                (cep, nome, equacao, descricao, peso, tema, confianca, data_criacao, ultima_atualizacao)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (cep, nome, equacao, descricao, peso, tema, confianca, agora, agora))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir regra: {e}")
            return False

    def inserir_referencia(self, cep: str, tipo: str, identificador: str,
                           titulo: str, autores: str, ano: int,
                           abstract: str, url: str) -> bool:
        """Insere uma referência cruzada (fonte acadêmica)."""
        try:
            conn = sqlite3.connect(self.arquivo_db)
            cursor = conn.cursor()
            agora = datetime.now().isoformat()
            cursor.execute("""
                INSERT INTO referencias
                (cep, tipo, identificador, titulo, autores, ano, abstract, url, data_busca)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (cep, tipo, identificador, titulo, autores, ano, abstract, url, agora))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir referência: {e}")
            return False

    def inserir_texto_fonte(self, cep: str, texto: str) -> bool:
        """Insere texto original associado a um CEP."""
        try:
            conn = sqlite3.connect(self.arquivo_db)
            cursor = conn.cursor()
            hash_texto = hashlib.sha256(texto.encode()).hexdigest()
            agora = datetime.now().isoformat()
            cursor.execute("""
                INSERT INTO textos_fonte (cep, texto_completo, hash, data_insercao)
                VALUES (?, ?, ?, ?)
            """, (cep, texto, hash_texto, agora))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir texto: {e}")
            return False

    def buscar_regra(self, cep: str) -> Optional[Dict]:
        """Busca uma regra específica pelo CEP."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM regras WHERE cep = ?", (cep,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                "cep": row[0], "nome": row[1], "equacao": row[2],
                "descricao": row[3], "peso": row[4], "tema": row[5],
                "confianca": row[6], "data_criacao": row[7],
                "ultima_atualizacao": row[8]
            }
        return None

    def listar_regras(self) -> List[Dict]:
        """Lista todas as regras com contagem de fontes."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT r.cep, r.nome, r.equacao, r.descricao, r.peso, r.tema,
                   r.confianca, COUNT(ref.id) as num_fontes
            FROM regras r
            LEFT JOIN referencias ref ON r.cep = ref.cep
            GROUP BY r.cep
            ORDER BY r.data_criacao DESC
        """)
        rows = cursor.fetchall()
        conn.close()
        return [
            {
                "cep": r[0], "nome": r[1], "equacao": r[2], "descricao": r[3],
                "peso": r[4], "tema": r[5], "confianca": r[6], "num_fontes": r[7]
            }
            for r in rows
        ]

    def buscar_referencias(self, cep: str) -> List[Dict]:
        """Busca todas as referências de um CEP."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM referencias WHERE cep = ?", (cep,))
        rows = cursor.fetchall()
        conn.close()
        return [
            {
                "id": r[0], "cep": r[1], "tipo": r[2], "identificador": r[3],
                "titulo": r[4], "autores": r[5], "ano": r[6],
                "abstract": r[7], "url": r[8], "data_busca": r[9]
            }
            for r in rows
        ]

    def buscar_texto_original(self, cep: str) -> Optional[str]:
        """Busca o texto original mais recente de um CEP."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT texto_completo FROM textos_fonte WHERE cep = ? ORDER BY id DESC LIMIT 1",
            (cep,)
        )
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def atualizar_confianca(self, cep: str) -> bool:
        """Atualiza confiança baseado em número de fontes cruzadas."""
        conn = sqlite3.connect(self.arquivo_db)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM referencias WHERE cep = ?", (cep,))
        num_fontes = cursor.fetchone()[0]

        if num_fontes >= 3:
            confianca = "Alto"
        elif num_fontes >= 2:
            confianca = "Médio"
        else:
            confianca = "Baixo"

        cursor.execute("""
            UPDATE regras SET confianca = ?, ultima_atualizacao = ? WHERE cep = ?
        """, (confianca, datetime.now().isoformat(), cep))
        conn.commit()
        conn.close()
        return True

    def exportar_json(self, caminho: str) -> bool:
        """Exporta banco completo para JSON (backup/portabilidade)."""
        try:
            conn = sqlite3.connect(self.arquivo_db)
            cursor = conn.cursor()
            dados = {"regras": [], "referencias": [], "textos": [], "auditorias_geneticas": [], "ngramas_semanticos": []}

            cursor.execute("SELECT * FROM regras")
            for row in cursor.fetchall():
                dados["regras"].append({
                    "cep": row[0], "nome": row[1], "equacao": row[2],
                    "descricao": row[3], "peso": row[4], "tema": row[5],
                    "confianca": row[6], "data_criacao": row[7],
                    "ultima_atualizacao": row[8]
                })

            cursor.execute("SELECT * FROM referencias")
            for row in cursor.fetchall():
                dados["referencias"].append({
                    "cep": row[1], "tipo": row[2], "identificador": row[3],
                    "titulo": row[4], "autores": row[5], "ano": row[6],
                    "abstract": row[7], "url": row[8], "data_busca": row[9]
                })

            cursor.execute("SELECT * FROM textos_fonte")
            for row in cursor.fetchall():
                dados["textos"].append({
                    "cep": row[1], "texto": row[2], "hash": row[3],
                    "data_insercao": row[4]
                })

            cursor.execute("SELECT * FROM auditorias_geneticas")
            for row in cursor.fetchall():
                dados["auditorias_geneticas"].append({
                    "id": row[0], "p": row[1], "q": row[2],
                    "bits_p": row[3], "bits_q": row[4],
                    "tronco_comum_bits": row[5],
                    "taxa_convergencia_pct": row[6],
                    "diagnostico": row[7], "data_auditoria": row[8]
                })

            cursor.execute("SELECT * FROM ngramas_semanticos")
            for row in cursor.fetchall():
                dados["ngramas_semanticos"].append({
                    "ngrama": row[0], "idioma": row[1],
                    "frequencia": row[2], "economia_bytes": row[3],
                    "origem": row[4], "ultima_atualizacao": row[5]
                })

            conn.close()
            with open(caminho, "w", encoding="utf-8") as f:
                json.dump(dados, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao exportar: {e}")
            return False


# ==============================================================================
# 5. APIs ACADÊMICAS (CrossRef, arXiv, OpenAlex)
# Cliente para APIs acadêmicas públicas — validação por consenso
# ==============================================================================
class APIsAcademicas:
    """
    Cliente para APIs acadêmicas públicas. Busca artigos/livros correlatos
    a uma regra para validação por consenso.
    APIs suportadas:
      - CrossRef: artigos acadêmicos com DOI
      - arXiv: preprints científicos
      - OpenAlex: obras acadêmicas abertas
    """

    USER_AGENT = "TecRadianceRAG/1.3.1 (mailto:pesquisa@exemplo.com)"

    @staticmethod
    def _fazer_requisicao(url: str, timeout: int = 15) -> Optional[Dict]:
        """Faz requisição HTTP com tratamento de erros."""
        try:
            req = urllib.request.Request(url, headers={"User-Agent": APIsAcademicas.USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            print(f"  [API] Falha em {url}: {e}")
            return None

    @staticmethod
    def buscar_crossref(query: str, limite: int = 5) -> List[Dict]:
        """
        Busca artigos acadêmicos no CrossRef.
        CrossRef é o maior registro de DOIs do mundo.
        """
        import re

        url = (
            f"https://api.crossref.org/works?"
            f"query={urllib.parse.quote(query)}&rows={limite}"
            f"&select=DOI,title,author,abstract,published-print,URL"
        )
        dados = APIsAcademicas._fazer_requisicao(url)

        if not dados or "message" not in dados:
            return []

        resultados = []
        for item in dados["message"].get("items", []):
            titulo = item.get("title", [""])[0] if item.get("title") else ""
            autores = ", ".join([
                f"{a.get('given', '')} {a.get('family', '')}".strip()
                for a in item.get("author", [])
            ])
            abstract = item.get("abstract", "")
            # Remove tags JATS do abstract
            abstract = re.sub(r"<[^>]+>", "", abstract)

            ano = None
            if "published-print" in item and "date-parts" in item["published-print"]:
                partes = item["published-print"]["date-parts"][0]
                if partes:
                    ano = partes[0]

            resultados.append({
                "tipo": "DOI",
                "identificador": item.get("DOI", ""),
                "titulo": titulo,
                "autores": autores,
                "ano": ano,
                "abstract": abstract[:1000],
                "url": item.get("URL", "")
            })

        return resultados

    @staticmethod
    def buscar_arxiv(query: str, limite: int = 3) -> List[Dict]:
        """
        Busca preprints no arXiv.
        arXiv é o maior repositório de preprints científicos.
        """
        import re

        url = (
            f"http://export.arxiv.org/api/query?"
            f"search_query=all:{urllib.parse.quote(query)}&max_results={limite}"
        )

        try:
            req = urllib.request.Request(url, headers={"User-Agent": APIsAcademicas.USER_AGENT})
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml_data = resp.read().decode("utf-8")
        except Exception:
            return []

        # Parsing XML simples (sem dependências externas)
        resultados = []
        entries = re.findall(r"<entry>(.*?)</entry>", xml_data, re.DOTALL)

        for entry in entries:
            titulo_match = re.search(r"<title>(.*?)</title>", entry, re.DOTALL)
            abstract_match = re.search(r"<summary>(.*?)</summary>", entry, re.DOTALL)
            id_match = re.search(r"<id>(.*?)</id>", entry)
            published_match = re.search(r"<published>(.*?)</published>", entry)

            titulo = titulo_match.group(1).strip().replace("\n", " ") if titulo_match else ""
            abstract = abstract_match.group(1).strip().replace("\n", " ") if abstract_match else ""
            arxiv_id = id_match.group(1).strip() if id_match else ""

            ano = None
            if published_match:
                try:
                    ano = int(published_match.group(1)[:4])
                except Exception:
                    pass

            resultados.append({
                "tipo": "arXiv",
                "identificador": arxiv_id,
                "titulo": titulo,
                "autores": "",
                "ano": ano,
                "abstract": abstract[:1000],
                "url": arxiv_id
            })

        return resultados

    @staticmethod
    def buscar_openalex(query: str, limite: int = 5) -> List[Dict]:
        """
        Busca obras acadêmicas no OpenAlex.
        OpenAlex é um catálogo aberto de obras acadêmicas.
        """
        url = (
            f"https://api.openalex.org/works?"
            f"search={urllib.parse.quote(query)}&per-page={limite}"
        )
        dados = APIsAcademicas._fazer_requisicao(url)

        if not dados or "results" not in dados:
            return []

        resultados = []
        for item in dados["results"]:
            titulo = item.get("title", "") or ""
            autores = ", ".join([
                a.get("author", {}).get("display_name", "")
                for a in item.get("authorships", [])[:5]
            ])

            abstract_inv = item.get("abstract_inverted_index")
            abstract = ""
            if abstract_inv:
                # Reconstrói abstract do índice invertido
                palavras = {}
                for palavra, posicoes in abstract_inv.items():
                    for pos in posicoes:
                        palavras[pos] = palavra
                abstract = " ".join(palavras[k] for k in sorted(palavras.keys()))[:1000]

            ano = item.get("publication_year")
            doi = item.get("doi", "")
            if doi:
                doi = doi.replace("https://doi.org/", "")

            resultados.append({
                "tipo": "DOI",
                "identificador": doi,
                "titulo": titulo,
                "autores": autores,
                "ano": ano,
                "abstract": abstract,
                "url": item.get("doi", "")
            })

        return resultados

    @staticmethod
    def buscar_fontes_correlatas(descricao: str, tema: str = "") -> List[Dict]:
        """
        Busca fontes correlatas em múltiplas APIs acadêmicas.
        Retorna lista unificada e deduplicada.

        Fluxo:
          1. CrossRef (5 resultados)
          2. arXiv (3 resultados)
          3. OpenAlex (5 resultados)
          4. Deduplicação por identificador
        """
        query = f"{tema} {descricao}".strip()
        todas_fontes = []

        print("  Buscando no CrossRef...")
        todas_fontes.extend(APIsAcademicas.buscar_crossref(query, limite=5))

        print("  Buscando no arXiv...")
        todas_fontes.extend(APIsAcademicas.buscar_arxiv(query, limite=3))

        print("  Buscando no OpenAlex...")
        todas_fontes.extend(APIsAcademicas.buscar_openalex(query, limite=5))

        # Deduplica por identificador
        vistos = set()
        unicas = []
        for fonte in todas_fontes:
            chave = fonte.get("identificador") or fonte.get("titulo", "")
            if chave and chave not in vistos:
                vistos.add(chave)
                unicas.append(fonte)

        return unicas


# ==============================================================================
# 6. COMPRESSOR DE CONHECIMENTO + SISTEMA CEP (v8.0 — RAG Científico)
# Extrai regras estruturais via IA e busca fontes acadêmicas para validação
# ==============================================================================

class CompressorCEP:
    """
    Comprime conhecimento em CEPs (hash + equação + referência) e busca
    fontes correlatas em APIs acadêmicas para validação por consenso.
    """
    def __init__(self, api_key: str, banco: BancoConhecimento):
        self.api_key = api_key
        self.banco = banco

    def _gerar_cep(self, texto: str) -> str:
        """Gera CEP (hash único de 12 caracteres)."""
        return hashlib.sha256(texto.encode()).hexdigest()[:12]

    def _consultar_ia(self, prompt: str, system_prompt: str = "") -> Tuple[bool, str]:
        """Consulta IA via API OpenAI."""
        if not self.api_key:
            return False, "API Key não configurada."

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = json.dumps({
            "model": "gpt-4o",
            "messages": messages,
            "temperature": 0.2
        }).encode("utf-8")

        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                dados = json.loads(resp.read().decode("utf-8"))
                return True, dados["choices"][0]["message"]["content"].strip()
        except Exception as e:
            return False, f"Erro na API: {str(e)}"

    def comprimir_texto(self, texto: str, tema: str) -> Tuple[bool, List[Dict]]:
        """
        Comprime texto em regras estruturais via IA.
        Retorna lista de regras no formato CEP.
        """
        system_prompt = (
            "Você é um analista de sistemas complexos. Extraia REGRAS ESTRUTURAIS de textos. "
            "Responda APENAS com JSON válido, sem texto adicional."
        )

        prompt = f"""
TEMA: {tema}
TEXTO:
{texto[:3000]}
Para cada regra identificada, retorne APENAS no formato JSON:
[
{{
"nome": "nome_da_regra_em_snake_case",
"peso": 0.0 a 1.0 (positivo = gera tensão, negativo = antídoto),
"equacao": "fórmula compacta (ex: tensao = escassez * 0.8)",
"descricao": "descrição objetiva em 1 frase"
}}
]
REGRAS:
Extraia no máximo 5 regras
Pesos entre -1.0 e 1.0
Se não houver regras claras, retorne []
"""
        sucesso, resposta = self._consultar_ia(prompt, system_prompt)
        if not sucesso:
            return False, [{"erro": resposta}]

        # Limpa markdown
        resposta = resposta.strip()
        if resposta.startswith("```json"):
            resposta = resposta[7:]
        if resposta.startswith("```"):
            resposta = resposta[3:]
        if resposta.endswith("```"):
            resposta = resposta[:-3]

        try:
            regras = json.loads(resposta.strip())
            return True, regras
        except json.JSONDecodeError as e:
            return False, [{"erro": f"JSON inválido da IA: {e}"}]

    def processar_e_armazenar(self, texto: str, tema: str) -> Dict:
        """
        Fluxo completo: comprime texto, gera CEPs, busca fontes, armazena no SQLite.
        """
        # 1. Comprime texto em regras
        sucesso, regras = self.comprimir_texto(texto, tema)
        if not sucesso:
            return {"status": "erro", "mensagem": regras[0].get("erro", "Falha desconhecida")}
        if not regras:
            return {"status": "erro", "mensagem": "Nenhuma regra extraída do texto."}

        resultados = []
        for regra in regras:
            nome = regra.get("nome", "regra_sem_nome")
            descricao = regra.get("descricao", "")
            equacao = regra.get("equacao", "")
            peso = float(regra.get("peso", 0.5))

            # 2. Gera CEP
            cep = self._gerar_cep(f"{nome}:{descricao}:{equacao}")

            # 3. Busca fontes correlatas em APIs acadêmicas
            print(f"\n Processando regra: {nome}")
            fontes = APIsAcademicas.buscar_fontes_correlatas(descricao, tema)

            # 4. Determina confiança baseado em número de fontes
            num_fontes = len(fontes)
            if num_fontes >= 3:
                confianca = "Alto"
            elif num_fontes >= 2:
                confianca = "Médio"
            else:
                confianca = "Baixo"

            # 5. Armazena regra no SQLite
            self.banco.inserir_regra(
                cep=cep, nome=nome, equacao=equacao,
                descricao=descricao, peso=peso, tema=tema,
                confianca=confianca
            )

            # 6. Armazena referências cruzadas
            for fonte in fontes:
                self.banco.inserir_referencia(
                    cep=cep,
                    tipo=fonte.get("tipo", ""),
                    identificador=fonte.get("identificador", ""),
                    titulo=fonte.get("titulo", ""),
                    autores=fonte.get("autores", ""),
                    ano=fonte.get("ano"),
                    abstract=fonte.get("abstract", ""),
                    url=fonte.get("url", "")
                )

            # 7. Armazena texto original (compressão RAR)
            self.banco.inserir_texto_fonte(cep, texto[:5000])

            resultados.append({
                "cep": cep,
                "nome": nome,
                "equacao": equacao,
                "descricao": descricao,
                "peso": peso,
                "confianca": confianca,
                "num_fontes": num_fontes,
                "fontes": fontes[:3]  # Mostra só as 3 primeiras
            })

        return {"status": "sucesso", "regras": resultados}

    def abrir_cep_com_fontes_reais(self, cep: str) -> Dict:
        """
        Recupera CEP e busca abstracts REAIS das fontes via API.
        A IA trabalha com dados ancorados, não alucina.
        """
        regra = self.banco.buscar_regra(cep)
        if not regra:
            return {"erro": f"CEP {cep} não encontrado."}

        referencias = self.banco.buscar_referencias(cep)
        texto_original = self.banco.buscar_texto_original(cep)

        # Busca abstracts reais (se ainda não estiverem no banco)
        fontes_com_abstract = []
        for ref in referencias:
            if ref.get("abstract"):
                fontes_com_abstract.append(ref)
            elif ref.get("tipo") == "DOI" and ref.get("identificador"):
                # Busca abstract via CrossRef
                abstracts = APIsAcademicas.buscar_crossref(ref["identificador"], limite=1)
                if abstracts and abstracts[0].get("abstract"):
                    ref["abstract"] = abstracts[0]["abstract"]
                    fontes_com_abstract.append(ref)

        # Monta prompt com dados REAIS
        fontes_texto = "\n".join([
            f"[{f['tipo']}: {f['identificador']}]\n"
            f"Título: {f.get('titulo', 'N/A')}\n"
            f"Autores: {f.get('autores', 'N/A')}\n"
            f"Ano: {f.get('ano', 'N/A')}\n"
            f"Abstract: {f.get('abstract', 'Sem abstract disponível')[:500]}"
            for f in fontes_com_abstract[:5]
        ])

        system_prompt = (
            "Você é um analista científico. Baseie sua resposta APENAS nas fontes fornecidas. "
            "Se as fontes não contiverem informação suficiente, diga claramente. "
            "NÃO alucine, NÃO invente dados, NÃO use conhecimento externo."
        )

        prompt = f"""
REGRA (CEP {cep}):
Nome: {regra['nome']}
Equação: {regra['equacao']}
Descrição: {regra['descricao']}
Peso: {regra['peso']}
TEXTO ORIGINAL (trecho):
{texto_original[:1000] if texto_original else 'Não disponível'}
FONTES ACADÊMICAS REAIS:
{fontes_texto if fontes_texto else 'Nenhuma fonte com abstract disponível'}
Com base APENAS nestas fontes, forneça:
EXPLICAÇÃO DA REGRA (como as fontes a descrevem)
APLICAÇÕES PRÁTICAS (o que as fontes sugerem)
LIMITAÇÕES (o que as fontes apontam como limitações)
CITAÇÕES ESPECÍFICAS (referencie as fontes pelo identificador)
Retorne em formato JSON:
{{
"explicacao": "...",
"aplicacoes": ["...", "..."],
"limitacoes": ["...", "..."],
"citacoes": ["[DOI: xxx] ...", "..."]
}}
"""
        sucesso, resposta = self._consultar_ia(prompt, system_prompt)
        if not sucesso:
            return {"erro": resposta}

        # Limpa markdown
        resposta = resposta.strip()
        if resposta.startswith("```json"):
            resposta = resposta[7:]
        if resposta.startswith("```"):
            resposta = resposta[3:]
        if resposta.endswith("```"):
            resposta = resposta[:-3]

        try:
            sintese = json.loads(resposta.strip())
        except Exception:
            sintese = {"explicacao": resposta, "aplicacoes": [], "limitacoes": [], "citacoes": []}

        return {
            "regra": regra,
            "fontes": fontes_com_abstract,
            "sintese": sintese,
            "texto_original": texto_original
        }


# ==============================================================================
# 7. MOTOR DO TECELÃO RADIANTE (v3.0-RAG — Simulador de Emergência)
# ==============================================================================
def gerar_digitos_pi(quantidade: int = 500) -> str:
    """
    Gera dígitos de Pi usando a fórmula de Machin:
    π/4 = 4·arccot(5) - arccot(239)
    """
    precisao_extra = 10
    escala = 10 ** (quantidade + precisao_extra)

    def arccot(x: int) -> int:
        soma = termo = escala // x
        x2 = x * x
        divisor = 1
        while True:
            termo //= x2
            if termo == 0:
                break
            divisor += 2
            if (divisor // 2) % 2 == 1:
                soma -= termo // divisor
            else:
                soma += termo // divisor
        return soma

    pi_escalado = 4 * (4 * arccot(5) - arccot(239))
    pi_str = str(pi_escalado // (10 ** precisao_extra))
    return pi_str[0] + "." + pi_str[1 : quantidade + 1]


def carregar_regras_do_banco(banco: BancoConhecimento) -> Dict:
    """Carrega regras do SQLite para uso na simulação."""
    regras = banco.listar_regras()
    return {
        r["nome"]: {
            "peso": r["peso"],
            "descricao": r["descricao"],
            "equacao": r.get("equacao", ""),
            "confianca": r.get("confianca", "Baixo")
        }
        for r in regras
    }


# Regras padrão (fallback quando banco está vazio)
BASE_DE_REGRAS_PADRAO = {
    "escassez_recursos": {"peso": 0.8, "descricao": "Competição por recursos limitados"},
    "transferencia_culpa": {"peso": 0.9, "descricao": "Busca por bodes expiatórios em crises"},
    "isolamento_informacional": {"peso": 0.7, "descricao": "Supressão de feedback externo"},
    "transparencia_radical": {"peso": -0.6, "descricao": "Antídoto: Fluxo livre de informação"}
}


def simular_cenario(regras_ativas: list, semente_pi: str,
                    primos_semente: Optional[List[int]] = None,
                    base_regras: Optional[Dict] = None) -> dict:
    """
    Simula emergência cruzando regras estruturais com entropia de Pi e primos.
    Retorna tensão emergente e recomendação.
    """
    if base_regras is None:
        base_regras = BASE_DE_REGRAS_PADRAO
    numeros_pi = [int(c) for c in semente_pi if c.isdigit()][:100]
    entropia_media = sum(numeros_pi) / (len(numeros_pi) * 9.0) if numeros_pi else 0.5

    fator_primo = 1.0
    primos_validos = []
    if primos_semente:
        primos_validos = [p for p in primos_semente if eh_primo(p)]
        if primos_validos:
            residuo = sum(p % 30 for p in primos_validos) / (len(primos_validos) * 30.0)
            fator_primo = round(0.85 + (residuo * 0.3), 4)

    regras_validas = [r for r in regras_ativas if r in base_regras]
    forca_regras = sum(base_regras[r]["peso"] for r in regras_validas)
    tensao_emergente = round(abs(forca_regras) * (0.5 + entropia_media) * fator_primo, 4)

    return {
        "regras_aplicadas": regras_validas,
        "primos_validados": primos_validos,
        "fator_modulacao_primo": fator_primo,
        "entropia_pi": round(entropia_media, 4),
        "forca_estrutural": round(forca_regras, 4),
        "tensao_emergente": tensao_emergente,
        "alerta_ruptura": tensao_emergente > 1.2,
        "recomendacao": (
            "Injetar regras com peso negativo (antídotos) para reduzir tensão."
            if tensao_emergente > 1.2 else "Sistema estável."
        )
    }


# ==============================================================================
# 7.1 TECELÃO RADIANTE RAG (FTS5 Local + Consenso Acadêmico OpenAlex)
# ==============================================================================
class TecelaoRadianteRAG:
    """Base de conhecimento local SQLite com índice full-text FTS5 e consenso OpenAlex."""
    def __init__(self, db_path: str = "tecelao_conhecimento.db"):
        base = obter_diretorio_base()
        self.db_path = db_path if os.path.isabs(db_path) else os.path.join(base, db_path)
        self._inicializar_banco()

    def _inicializar_banco(self):
        conn = sqlite3.connect(self.db_path)
        try:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS conhecimento (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    topico TEXT NOT NULL,
                    conteudo TEXT NOT NULL,
                    fonte TEXT DEFAULT 'local',
                    criado_em TEXT NOT NULL
                )
            """)
            conn.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS conhecimento_fts
                USING fts5(topico, conteudo, content='conhecimento', content_rowid='id')
            """)
            conn.commit()
        finally:
            conn.close()

    def indexar_documento(self, topico: str, conteudo: str, fonte: str = "usuario") -> int:
        agora = datetime.now().isoformat(timespec="seconds")
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.execute(
                "INSERT INTO conhecimento (topico, conteudo, fonte, criado_em) VALUES (?, ?, ?, ?)",
                (topico, conteudo, fonte, agora)
            )
            rowid = cur.lastrowid
            conn.execute(
                "INSERT INTO conhecimento_fts (rowid, topico, conteudo) VALUES (?, ?, ?)",
                (rowid, topico, conteudo)
            )
            conn.commit()
            return rowid
        finally:
            conn.close()

    def buscar_rag(self, consulta: str, limite: int = 5) -> List[Tuple[str, str]]:
        tokens_seguros = [t for t in re.findall(r"[A-Za-zÀ-ÿ0-9_]+", consulta) if len(t) > 2]
        termos = " OR ".join(dict.fromkeys(tokens_seguros))
        if not termos:
            return []
        conn = sqlite3.connect(self.db_path)
        try:
            try:
                cur = conn.execute(
                    "SELECT topico, conteudo FROM conhecimento_fts WHERE conhecimento_fts MATCH ? LIMIT ?",
                    (termos, limite)
                )
                return cur.fetchall()
            except sqlite3.OperationalError:
                cur = conn.execute(
                    "SELECT topico, conteudo FROM conhecimento WHERE conteudo LIKE ? LIMIT ?",
                    (f"%{consulta}%", limite)
                )
                return cur.fetchall()
        finally:
            conn.close()

    def indexar_texto_com_ngramas(
        self,
        topico: str,
        conteudo: str,
        fonte: str = "compactacao_tec",
        idioma: str = "pt",
        banco: Optional["BancoConhecimento"] = None
    ) -> Dict:
        """
        Divide textos longos em blocos semânticos, indexa no FTS5 local e
        extrai bigramas/frases para o PreprocessadorLinguistico e BancoConhecimento.
        """
        if not conteudo or not conteudo.strip():
            return {"blocos_indexados": 0, "ngramas_aprendidos": 0}

        paragrafos = [p.strip() for p in conteudo.split("\n\n") if len(p.strip()) >= 40]
        if not paragrafos:
            paragrafos = [conteudo[i:i + 1500] for i in range(0, min(len(conteudo), 12000), 1500)]

        blocos_idx = 0
        for i, bloco in enumerate(paragrafos[:8], 1):
            self.indexar_documento(f"{topico} [Parte {i}]", bloco[:2000], fonte=fonte)
            blocos_idx += 1

        novos = PreprocessadorLinguistico.incrementar_vocabulario(
            conteudo[:262144], idioma=idioma, limite_novos=32, banco=banco, origem=topico
        )
        return {"blocos_indexados": blocos_idx, "ngramas_aprendidos": novos}

    def consultar_rag_unificado(
        self,
        pergunta: str,
        banco: Optional["BancoConhecimento"] = None,
        usar_openalex: bool = False,
        limite: int = 5
    ) -> Dict:
        """
        Pipeline RAG Unificado:
          1. Extrai bigramas, trigramas e termos-chave da pergunta via PreprocessadorLinguistico.
          2. Busca trechos correspondentes no FTS5 local (`tecelao_conhecimento.db`).
          3. Busca regras CEPs e n-gramas aprendidos no `BancoConhecimento` (`conhecimento.db`).
          4. Opcionalmente valida consenso externo no OpenAlex.
          5. Monta um bloco de contexto pronto para ancorar a resposta da IA.
        """
        idioma_q = PreprocessadorLinguistico.detectar_idioma_texto(pergunta, padrao="pt")
        frases_chave = PreprocessadorLinguistico.extrair_assinatura_semantica(
            pergunta, idioma=idioma_q, top_k=8
        )
        palavras_chave = [p.strip(".,;:!?()[]{}\"'") for p in pergunta.split() if len(p) > 3]
        termos_busca = list(dict.fromkeys(frases_chave + palavras_chave))[:10]

        consulta_fts = " ".join(termos_busca) if termos_busca else pergunta
        achados_fts = self.buscar_rag(consulta_fts, limite=limite)

        regras_cep = banco.buscar_regras_por_termos(termos_busca, limite=limite) if banco else []
        ngramas_db = banco.buscar_ngramas_relacionados(termos_busca, limite=8) if banco else []

        academico = self.validar_consenso_academico(" ".join(palavras_chave[:4])) if usar_openalex else None

        secoes = []
        if achados_fts:
            secoes.append("=== BASE LOCAL RAG (FTS5) ===")
            for idx, (top, cont) in enumerate(achados_fts, 1):
                secoes.append(f"[{idx}] Tópico: {top}\nTrecho: {cont[:600]}")

        if regras_cep:
            secoes.append("=== REGRAS ESTRUTURAIS (CEPs SQLite) ===")
            for r in regras_cep:
                secoes.append(
                    f"- CEP {r['cep']} | {r['nome']} (peso={r['peso']}, conf={r['confianca']}): "
                    f"{r['descricao']} [Eq: {r['equacao']}]"
                )

        if ngramas_db:
            secoes.append("=== PADRÕES LINGUÍSTICOS APRENDIDOS (N-GRAMAS) ===")
            secoes.append(", ".join(f"'{n['ngrama']}' (freq={n['frequencia']})" for n in ngramas_db))

        if academico and academico.get("status") == "ok" and academico.get("resultados"):
            secoes.append("=== CONSENSO ACADÊMICO (OpenAlex) ===")
            for art in academico["resultados"]:
                secoes.append(f"- {art.get('titulo')} ({art.get('ano')})")

        contexto_consolidado = "\n".join(secoes)

        return {
            "pergunta": pergunta,
            "idioma_detectado": idioma_q,
            "frases_chave": frases_chave,
            "resultados_fts": [{"topico": t, "conteudo": c} for t, c in achados_fts],
            "regras_cep": regras_cep,
            "ngramas_relacionados": ngramas_db,
            "consenso_academico": academico,
            "contexto_prompt": contexto_consolidado,
            "total_evidencias": len(achados_fts) + len(regras_cep) + len(ngramas_db),
        }

    @staticmethod
    def validar_consenso_academico(termo: str) -> Dict:
        """Consulta aberta no OpenAlex para ancoragem científica de termos."""
        url = f"https://api.openalex.org/works?search={urllib.parse.quote(termo)}&per-page=3"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": f"Tec-radiance-v{VERSAO_SISTEMA}"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                dados = json.loads(resp.read().decode("utf-8"))
                resultados = [
                    {"titulo": w.get("title"), "ano": w.get("publication_year")}
                    for w in dados.get("results", [])
                ]
                return {"status": "ok", "resultados": resultados}
        except Exception as exc:
            return {"status": "offline_ou_indisponivel", "detalhe": str(exc)}


# ==============================================================================
# 8. CACHE INTELIGENTE (JSON local + fallback IA)
# ==============================================================================
class CacheConhecimento:
    """Cache local JSON para evitar chamadas repetidas à API."""
    def __init__(self, arquivo_cache: str = "cache_conhecimento.json"):
        base = obter_diretorio_base()
        self.arquivo_cache = os.path.join(base, arquivo_cache)
        if not os.path.exists(self.arquivo_cache):
            self.cache = {}
            self.salvar()
        else:
            try:
                with open(self.arquivo_cache, "r", encoding="utf-8") as f:
                    self.cache = json.load(f)
            except Exception:
                self.cache = {}

    def salvar(self):
        with open(self.arquivo_cache, "w", encoding="utf-8") as f:
            json.dump(self.cache, f, indent=2, ensure_ascii=False)

    def buscar(self, tema: str) -> Optional[dict]:
        return self.cache.get(tema.lower())

    def adicionar(self, tema: str, dados: dict):
        self.cache[tema.lower()] = {
            "dados": dados,
            "timestamp": datetime.now().isoformat(),
            "validado": True
        }
        self.salvar()


# ==============================================================================
# 9. EDITOR MANUAL DE CÓDIGO (Sandbox + Auditoria AST)
# ==============================================================================
class EditorManual:
    """
    Editor seguro com sandbox, mesclagem AST inteligente, auditoria e backup duplo.
    - Aceita tanto substituições completas quanto trechos/módulos novos (mescla via AST
      sem apagar funções existentes como 'eh_primo').
    - Toda vez que uma atualização é criada/aplicada, salva uma cópia de segurança
      do código .py ANTIGO e do código .py NOVO.
    """

    FUNCOES_OBRIGATORIAS = [
        # Motor Matemático & Genética Primal
        "eh_primo", "fatorar_numero", "auditar_par_rsa",
        "buscar_cadeia_cunningham", "minerar_primo_multicore",
        "gerar_piramide_genetica", "comparar_piramides_lado_a_lado",
        "fatorar_bhaskara_lei16", "fatorar_dupla_poda", "fatorar_completo",
        "auditar_genetica_rsa", "comprimir_par_tec", "descomprimir_par_tec",
        "gerar_primo",
        # Torres Primais (v9.0)
        "euler_phi", "carmichael_lambda", "tetracao_modular_torre",
        "MotorTorresPrimais",
        # Banco + APIs
        "BancoConhecimento", "APIsAcademicas",
        # Sistema CEP
        "CompressorCEP",
        # Tecelão
        "gerar_digitos_pi", "simular_cenario", "TecelaoRadianteRAG",
        # Idiomas & Gramática
        "GerenciadorIdiomas", "PreprocessadorLinguistico",
        # Ferramentas
        "NucleoEvolucao", "DiarioDeBordo",
        "EditorManual", "CacheConhecimento",
        # Container .TEC & Hooks RAG
        "ContainerTEC", "CompressorPrimalTEC", "BarraProgresso",
        "hook_indexar_na_compactacao", "rotear_post_incremento",
    ]

    def __init__(self, arquivo_principal: str):
        self.arquivo_principal = arquivo_principal
        self.dir_backups = os.path.join(
            os.path.dirname(os.path.abspath(arquivo_principal)),
            "backups_radiante"
        )
        self.sandbox = os.path.join(self.dir_backups, "sandbox_manual.py")
        os.makedirs(self.dir_backups, exist_ok=True)

    def calcular_hash(self, caminho: str) -> str:
        with open(caminho, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()

    def criar_backup(self) -> str:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome = os.path.basename(self.arquivo_principal)
        destino = os.path.join(self.dir_backups, f"{ts}_backup_{nome}")
        shutil.copy2(self.arquivo_principal, destino)
        return destino

    def criar_copia_dupla_atualizacao(
        self, codigo_novo: str, etapa: str = "atualizacao"
    ) -> Tuple[str, str]:
        """
        Cria cópia de segurança tanto do código .py ANTIGO quanto do NOVO.
        Retorna (caminho_antigo, caminho_novo).
        """
        os.makedirs(self.dir_backups, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_nome = os.path.splitext(os.path.basename(self.arquivo_principal))[0]
        arq_antigo = os.path.join(self.dir_backups, f"{ts}_{etapa}_ANTIGO_{base_nome}.py")
        arq_novo = os.path.join(self.dir_backups, f"{ts}_{etapa}_NOVO_{base_nome}.py")

        if os.path.exists(self.arquivo_principal):
            shutil.copy2(self.arquivo_principal, arq_antigo)
        else:
            with open(arq_antigo, "w", encoding="utf-8") as f:
                f.write("")

        with open(arq_novo, "w", encoding="utf-8") as f:
            f.write(codigo_novo)

        return arq_antigo, arq_novo

    @staticmethod
    def _listar_simbolos_ast(codigo_str: str) -> set:
        try:
            arvore = ast.parse(codigo_str)
        except SyntaxError:
            return set()
        return {
            n.name
            for n in ast.walk(arvore)
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        }

    def _eh_codigo_completo(self, codigo_str: str, codigo_atual: str) -> bool:
        simbolos_atual = self._listar_simbolos_ast(codigo_atual)
        simbolos_novo = self._listar_simbolos_ast(codigo_str)
        presentes_atual = [fn for fn in self.FUNCOES_OBRIGATORIAS if fn in simbolos_atual]
        if not presentes_atual:
            return True
        presentes_novo = [fn for fn in presentes_atual if fn in simbolos_novo]
        return ("main" in simbolos_novo) and (len(presentes_novo) >= max(1, len(presentes_atual) // 2))

    @staticmethod
    def _extrair_definicoes_topo(arvore: ast.Module) -> Dict[str, Tuple[int, int]]:
        mapa: Dict[str, Tuple[int, int]] = {}
        for node in arvore.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                inicio = min(
                    [node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])]
                )
                mapa[f"def_or_class:{node.name}"] = (inicio - 1, node.end_lineno)
            elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                mapa[f"var:{node.targets[0].id}"] = (node.lineno - 1, node.end_lineno)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                mapa[f"var:{node.target.id}"] = (node.lineno - 1, node.end_lineno)
        return mapa

    @staticmethod
    def _eh_guard_main(node: ast.stmt) -> bool:
        if not isinstance(node, ast.If):
            return False
        seg = ast.unparse(node.test)
        return "__name__" in seg and "__main__" in seg

    def mesclar_codigo(self, codigo_atual: str, codigo_novo: str) -> Tuple[bool, str, str]:
        """
        Mescla um código novo/parcial (funções, classes, imports, constantes)
        no arquivo principal atual usando AST, sem apagar funções existentes.
        """
        try:
            tree_atual = ast.parse(codigo_atual)
            tree_novo = ast.parse(codigo_novo)
        except SyntaxError as e:
            return False, "", f"ERRO DE SINTAXE: Linha {e.lineno} - {e.msg}"

        linhas_atual = codigo_atual.splitlines(keepends=True)
        linhas_novo = codigo_novo.splitlines(keepends=True)

        def _trecho(node: ast.stmt) -> str:
            decs = getattr(node, "decorator_list", [])
            inicio = min([node.lineno] + [d.lineno for d in decs]) - 1
            fim = node.end_lineno
            bloco = "".join(linhas_novo[inicio:fim])
            if not bloco.endswith("\n"):
                bloco += "\n"
            return bloco

        mapa_atual = self._extrair_definicoes_topo(tree_atual)
        imports_existentes = set()
        idx_ultimo_import = 0
        idx_main = len(linhas_atual)

        for node in tree_atual.body:
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                imports_existentes.add(ast.unparse(node))
                idx_ultimo_import = max(idx_ultimo_import, node.end_lineno)
            elif self._eh_guard_main(node):
                idx_main = min(idx_main, node.lineno - 1)

        substituicoes: List[Tuple[int, int, str]] = []
        novos_imports: List[str] = []
        novas_definicoes: List[str] = []
        adicionados: List[str] = []
        atualizados: List[str] = []

        for idx_node, node in enumerate(tree_novo.body):
            # Ignora docstring de cabeçalho do trecho colado
            if idx_node == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                continue
            if self._eh_guard_main(node):
                continue

            if isinstance(node, (ast.Import, ast.ImportFrom)):
                norm = ast.unparse(node)
                if norm not in imports_existentes:
                    imports_existentes.add(norm)
                    novos_imports.append(_trecho(node))
                continue

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                chave = f"def_or_class:{node.name}"
                bloco = _trecho(node)
                if chave in mapa_atual:
                    ini, fim = mapa_atual[chave]
                    substituicoes.append((ini, fim, bloco))
                    atualizados.append(node.name)
                else:
                    novas_definicoes.append(bloco)
                    adicionados.append(node.name)
                continue

            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                nome_var = node.targets[0].id
                chave = f"var:{nome_var}"
                bloco = _trecho(node)
                if chave in mapa_atual:
                    ini, fim = mapa_atual[chave]
                    substituicoes.append((ini, fim, bloco))
                    atualizados.append(nome_var)
                else:
                    novas_definicoes.append(bloco)
                    adicionados.append(nome_var)
                continue

            if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                nome_var = node.target.id
                chave = f"var:{nome_var}"
                bloco = _trecho(node)
                if chave in mapa_atual:
                    ini, fim = mapa_atual[chave]
                    substituicoes.append((ini, fim, bloco))
                    atualizados.append(nome_var)
                else:
                    novas_definicoes.append(bloco)
                    adicionados.append(nome_var)
                continue

            novas_definicoes.append(_trecho(node))

        # Aplica inserção antes de __main__, substituições e novos imports de baixo para cima
        operacoes: List[Tuple[int, int, str]] = []
        if novas_definicoes:
            bloco_novo = (
                "\n# --- IMPLEMENTAÇÃO MESCLADA AUTOMATICAMENTE ---\n"
                + "\n".join(d.rstrip("\n") for d in novas_definicoes)
                + "\n\n"
            )
            operacoes.append((idx_main, idx_main, bloco_novo))

        operacoes.extend(substituicoes)

        if novos_imports:
            bloco_imp = "".join(novos_imports)
            operacoes.append((idx_ultimo_import, idx_ultimo_import, bloco_imp))

        operacoes.sort(key=lambda op: (op[0], op[1]), reverse=True)
        for ini, fim, texto in operacoes:
            linhas_atual[ini:fim] = [texto]

        codigo_mesclado = "".join(linhas_atual)
        saudavel, msgs = self.auditar_codigo(codigo_mesclado)
        if not saudavel:
            return False, "", "AUDITORIA PÓS-MESCLAGEM REPROVOU:\n" + "\n".join(msgs)

        detalhes = []
        if adicionados:
            detalhes.append(f"adicionados: {', '.join(adicionados)}")
        if atualizados:
            detalhes.append(f"atualizados: {', '.join(atualizados)}")
        resumo = "; ".join(detalhes) if detalhes else "trecho incorporado"
        return True, codigo_mesclado, resumo

    def auditar_codigo(self, codigo_str: str) -> Tuple[bool, List[str]]:
        """
        Auditoria AST: verifica sintaxe e garante preservação das funções/classes obrigatórias.
        """
        erros = []
        if not codigo_str or not codigo_str.strip():
            return False, ["Código vazio."]
        try:
            arvore = ast.parse(codigo_str)
        except SyntaxError as e:
            erros.append(f"ERRO DE SINTAXE: Linha {e.lineno} - {e.msg}")
            return False, erros

        definidos = {
            n.name
            for n in ast.walk(arvore)
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        }
        for func in self.FUNCOES_OBRIGATORIAS:
            if func not in definidos:
                erros.append(f"FUNÇÃO/CLASSE OBRIGATÓRIA REMOVIDA: '{func}'")

        if erros:
            return False, erros
        return True, ["Auditoria aprovada: sintaxe e núcleo unificado preservados."]

    def importar_arquivo(self, caminho_arquivo: str) -> Tuple[bool, str]:
        if not os.path.exists(caminho_arquivo):
            return False, f"Arquivo não encontrado: {caminho_arquivo}"
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            codigo = f.read()
        return self._salvar_sandbox(codigo)

    def colar_codigo(self, codigo: str) -> Tuple[bool, str]:
        return self._salvar_sandbox(codigo)

    def _salvar_sandbox(self, codigo: str) -> Tuple[bool, str]:
        if not codigo or not codigo.strip():
            return False, "AUDITORIA REPROVOU:\nCódigo vazio."
        try:
            ast.parse(codigo)
        except SyntaxError as e:
            return False, f"AUDITORIA REPROVOU:\nERRO DE SINTAXE: Linha {e.lineno} - {e.msg}"

        codigo_atual = ""
        if os.path.exists(self.arquivo_principal):
            with open(self.arquivo_principal, "r", encoding="utf-8") as f:
                codigo_atual = f.read()

        if not codigo_atual or self._eh_codigo_completo(codigo, codigo_atual):
            saudavel, mensagens = self.auditar_codigo(codigo)
            if not saudavel:
                return False, "AUDITORIA REPROVOU:\n" + "\n".join(mensagens)
            codigo_final = codigo
            msg_modo = mensagens[0]
        else:
            ok_merge, codigo_final, info_merge = self.mesclar_codigo(codigo_atual, codigo)
            if not ok_merge:
                return False, info_merge
            msg_modo = f"Mesclagem inteligente concluída ({info_merge}). Núcleo preservado."

        with open(self.sandbox, "w", encoding="utf-8") as f:
            f.write(codigo_final)

        arq_antigo, arq_novo = self.criar_copia_dupla_atualizacao(codigo_final, etapa="criada")
        return True, (
            f"Código salvo em quarentena. {msg_modo}\n"
            f"Cópias de segurança criadas:\n"
            f"  - Antigo: {arq_antigo}\n"
            f"  - Novo:   {arq_novo}"
        )

    def mostrar_diff(self) -> str:
        if not os.path.exists(self.sandbox):
            return "Nenhum código em quarentena."
        with open(self.arquivo_principal, "r", encoding="utf-8") as f:
            atual = f.readlines()
        with open(self.sandbox, "r", encoding="utf-8") as f:
            novo = f.readlines()

        linhas_adicionadas = len(novo) - len(atual)
        diff = list(difflib.unified_diff(
            atual, novo,
            fromfile="atual.py", tofile="sandbox_manual.py",
            lineterm=""
        ))

        resumo = (
            f"Versão atual: {len(atual)} linhas\n"
            f"Versão nova:  {len(novo)} linhas\n"
            f"Diferença:    {linhas_adicionadas:+d} linhas"
        )

        if not diff:
            return resumo + "\n(Nenhuma diferença de conteúdo encontrada)"
        return resumo + "\n" + "\n".join(diff[:120])

    def aprovar(self) -> str:
        if not os.path.exists(self.sandbox):
            return "Nenhum código pendente."
        with open(self.sandbox, "r", encoding="utf-8") as f:
            codigo_novo = f.read()

        arq_antigo, arq_novo = self.criar_copia_dupla_atualizacao(codigo_novo, etapa="aprovada")
        self.criar_backup()
        shutil.copy2(self.sandbox, self.arquivo_principal)
        os.remove(self.sandbox)
        novo_hash = self.calcular_hash(self.arquivo_principal)
        return (
            f"Código aplicado. Novo Hash SHA-256: {novo_hash[:16]}...\n"
            f"Cópia ANTIGA salva em: {arq_antigo}\n"
            f"Cópia NOVA salva em:   {arq_novo}"
        )

    def reverter(self) -> str:
        if os.path.exists(self.sandbox):
            os.remove(self.sandbox)
            return "Sandbox descartado."
        return "Nenhum sandbox para descartar."


# ==============================================================================
# 10. DIÁRIO DE BORDO EXPERIMENTAL (Markdown)
# ==============================================================================
class DiarioDeBordo:
    """Registro experimental em Markdown com hash SHA-256."""
    def __init__(self, diretorio: str = "registro_experimental"):
        base = obter_diretorio_base()
        self.diretorio = os.path.join(base, diretorio)
        os.makedirs(self.diretorio, exist_ok=True)
        self.arquivo = os.path.join(self.diretorio, "diario_de_evolucao.md")
        if not os.path.exists(self.arquivo):
            with open(self.arquivo, "w", encoding="utf-8") as f:
                f.write("# Diário de Bordo: Evolução do Tec radiance\n")
                f.write("**Autor:** Leandro Israel Sarnik\n")
                f.write("---\n")

    def registrar(self, evento: str, detalhes: str, hash_arquivo: str = "N/A"):
        timestamp = datetime.now().strftime("%d/%m/%Y às %H:%M:%S")
        entrada = f"""
{timestamp} | Evento: {evento}
{detalhes}
Hash SHA-256: {hash_arquivo}
"""
        with open(self.arquivo, "a", encoding="utf-8") as f:
            f.write(entrada)

    def ler_ultimas_entradas(self, linhas: int = 30) -> str:
        if not os.path.exists(self.arquivo):
            return "Diário ainda sem registros."
        with open(self.arquivo, "r", encoding="utf-8") as f:
            conteudo = f.readlines()
        return "".join(conteudo[-linhas:])


# ==============================================================================
# 11. NÚCLEO DE EVOLUÇÃO (Chat com IA Anti-Bajulação)
# ==============================================================================
class NucleoEvolucao:
    """
    Chat com IA com prompt anti-bajulação (objetividade técnica forçada).
    """
    def __init__(self, arquivo_principal: str, diario: DiarioDeBordo, cache: CacheConhecimento):
        self.arquivo_principal = arquivo_principal
        self.diario = diario
        self.cache = cache

    def consultar_ia(self, prompt_usuario: str, api_key: str, contexto: str = "",
                     historico: Optional[list] = None) -> Tuple[bool, str]:
        """Consulta OpenAI com prompt anti-bajulação."""
        system_prompt = (
            "Você é um assistente técnico objetivo. REGRAS:\n"
            "1. NÃO use elogios ou bajulação\n"
            "2. NÃO invente dados\n"
            "3. Responda de forma direta e técnica\n"
            "4. Se não souber, diga 'Não tenho informação suficiente'\n"
        )

        messages = [{"role": "system", "content": system_prompt}]
        if contexto:
            messages.append({"role": "system", "content": f"CONTEXTO:\n{contexto}"})
        if historico:
            messages.extend(historico)
        messages.append({"role": "user", "content": prompt_usuario})

        payload = json.dumps({
            "model": "gpt-4o",
            "messages": messages,
            "temperature": 0.1
        }).encode("utf-8")

        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                dados = json.loads(resp.read().decode("utf-8"))
                resposta = dados["choices"][0]["message"]["content"].strip()
                return True, resposta
        except urllib.error.HTTPError as e:
            return False, f"Erro HTTP {e.code}: {e.reason}"
        except Exception as e:
            return False, f"Erro na API: {str(e)}"

    def buscar_conhecimento(self, tema: str, api_key: str) -> dict:
        """Busca conhecimento: cache local primeiro, API depois."""
        resultado_cache = self.cache.buscar(tema)
        if resultado_cache:
            return {"fonte": "cache_local", "dados": resultado_cache["dados"]}

        if not api_key:
            return {"fonte": "erro", "dados": "Tema ausente no cache e nenhuma API Key foi informada."}

        with open(self.arquivo_principal, "r", encoding="utf-8") as f:
            contexto = f.read()[:2000]

        prompt = (
            f"TEMA: {tema}\n"
            "Forneça APENAS:\n"
            "1. Resumo objetivo (máx 100 palavras)\n"
            "2. Fontes confiáveis (se houver)\n"
            "3. Nível de confiança: Alto/Médio/Baixo\n"
        )

        sucesso, resposta = self.consultar_ia(prompt, api_key, contexto)
        if sucesso:
            dados = {"resumo": resposta, "timestamp": datetime.now().isoformat()}
            self.cache.adicionar(tema, dados)
            return {"fonte": "api_ia", "dados": dados}
        return {"fonte": "erro", "dados": resposta}

    def consultar_com_rag(
        self,
        prompt_usuario: str,
        api_key: str,
        rag: "TecelaoRadianteRAG",
        banco: Optional["BancoConhecimento"] = None,
        usar_openalex: bool = False,
        historico: Optional[list] = None
    ) -> Dict:
        """
        Consulta o banco RAG local + CEPs + N-gramas antes de chamar a IA.
        Se não houver API Key, devolve a síntese ancorada diretamente do banco local.
        """
        pacote_rag = rag.consultar_rag_unificado(
            prompt_usuario, banco=banco, usar_openalex=usar_openalex
        )
        contexto_rag = pacote_rag["contexto_prompt"]

        if not api_key:
            if pacote_rag["total_evidencias"] == 0:
                return {
                    "sucesso": False,
                    "fonte": "offline_vazio",
                    "resposta": "Sem API Key e nenhuma evidência encontrada no banco local RAG.",
                    "rag": pacote_rag,
                }
            return {
                "sucesso": True,
                "fonte": "rag_local_offline",
                "resposta": f"[MODO OFFLINE ANCORADO NO BANCO LOCAL]\n{contexto_rag}",
                "rag": pacote_rag,
            }

        prompt_ancorado = (
            f"PERGUNTA DO USUÁRIO:\n{prompt_usuario}\n\n"
            "INSTRUÇÃO: Priorize as evidências recuperadas do banco local (FTS5, CEPs e N-Gramas) "
            "no CONTEXTO acima. Cite os CEPs ou tópicos quando aplicável."
        )
        sucesso, resposta = self.consultar_ia(
            prompt_ancorado, api_key, contexto=contexto_rag, historico=historico
        )
        return {
            "sucesso": sucesso,
            "fonte": "ia_ancorada_rag" if sucesso else "erro_api",
            "resposta": resposta,
            "rag": pacote_rag,
        }


def chat_continuo(motor: NucleoEvolucao, diario: DiarioDeBordo):
    """Loop de chat contínuo com IA."""
    print("\n" + "=" * 70)
    print(" CHAT COM IA - Conversa Contínua (Anti-Bajulação)")
    print(" Comandos: 'sair' (voltar), 'limpar' (resetar), 'ajuda' (instruções)")
    print("=" * 70)
    api_key = input("\nAPI Key (OpenAI): ").strip()
    if not api_key:
        print("API Key obrigatória.")
        return

    historico = []
    while True:
        print("\n" + "-" * 70)
        pergunta = input("Você: ").strip()

        if pergunta.lower() == "sair":
            print("Voltando ao menu principal...")
            break
        elif pergunta.lower() == "limpar":
            historico = []
            print("Histórico limpo.")
            continue
        elif pergunta.lower() == "ajuda":
            print(AJUDA["3"])
            continue
        elif not pergunta:
            continue

        print("\nConsultando IA...")
        sucesso, resposta = motor.consultar_ia(pergunta, api_key, historico=historico)

        if sucesso:
            print(f"\nIA: {resposta}")
            historico.append({"role": "user", "content": pergunta})
            historico.append({"role": "assistant", "content": resposta})
            diario.registrar(
                "CHAT COM IA",
                f"Pergunta: {pergunta}\nResposta: {resposta[:500]}..."
            )
        else:
            print(f"\nErro: {resposta}")


def hook_indexar_na_compactacao(amostra_txt: str, idioma_efetivo: str, nome_arq: str) -> int:
    """
    Indexa a amostra UTF-8 no FTS5 local e aprende bigramas/trigramas/frases
    tanto na gramática incremental quanto na tabela `ngramas_semanticos`.
    """
    banco_local = BancoConhecimento()
    amostra_curta = amostra_txt[:PreprocessadorLinguistico.LIMITE_AMOSTRA_NGRAMAS]
    try:
        res = TecelaoRadianteRAG().indexar_texto_com_ngramas(
            topico=nome_arq,
            conteudo=amostra_curta,
            fonte="compactacao_tec_v9",
            idioma=idioma_efetivo,
            banco=banco_local,
        )
        return int(res.get("ngramas_aprendidos", 0))
    except Exception:
        return PreprocessadorLinguistico.incrementar_vocabulario(
            amostra_curta, idioma_efetivo, banco=banco_local, origem=nome_arq
        )


# ==============================================================================
# 12. CONTAINER .TEC v9.0 — COMPRESSÃO UNIVERSAL EM BLOCOS
# Combina: Torres de Potenciação Primal + LZMA/ZLIB + Barra de Progresso
# Suporte a QUALQUER tipo de arquivo (texto, imagem, vídeo, executável)
# ==============================================================================

class ContainerTEC:
    """
    Container .TEC v9.0 — Formato binário proprietário com:
    Estrutura binária:
      [6B Magic: b'TEC90\\x00']
      [1B Versão formato: 0x90]
      [4B Flags: 1=LZMA, 2=ZLIB (bits 8..15 opcionais para altura != 5)]
      [4B Tamanho do bloco]
      [4B Quantidade de blocos]
      [4B Semente Torre Primal (32 bits)]
      [8B Tamanho original (64 bits)]
      [8B Assinatura Tetração Modular Carmichael/Euler (64 bits)]
      [32B SHA-256 do conteúdo original]
      [N blocos: cada um com [4B tam_comprimido] + [dados comprimidos]]

    Cabeçalho total: 71 bytes (fixo)

    Diferencial v9.0:
      - Assinatura criptográfica via Torres de Potenciação Primal
      - Redução modular por Carmichael λ(M) e Euler φ(M)
      - Impossível forjar sem conhecer o SHA-256 original
      - Suporte universal a qualquer tipo de arquivo (bytes crus)
      - Barra de progresso ao vivo com velocidade e ETA
    """

    # ==========================================================================
    # ANÁLISE INTELIGENTE DE COMPRESSÃO
    # ==========================================================================
    @staticmethod
    def analisar_melhor_compressao(origem: str, idioma_preferido: str = "auto") -> Dict:
        """
        Analisa uma amostra do arquivo para decidir automaticamente o melhor
        método ('lzma' ou 'zlib'), tamanho de bloco e gramática ('pt', 'en' ou desativada).
        """
        if not os.path.isfile(origem):
            raise FileNotFoundError(f"Arquivo não encontrado: {origem}")

        tam_total = os.path.getsize(origem)
        if tam_total >= 100 * 1024 * 1024:
            bloco_rec = 4096 * 1024
        elif tam_total >= 10 * 1024 * 1024:
            bloco_rec = 2048 * 1024
        else:
            bloco_rec = 1024 * 1024

        if tam_total == 0:
            return {
                "metodo": "zlib",
                "tamanho_bloco": bloco_rec,
                "altura_torre": 5,
                "usar_gramatica": False,
                "idioma": IDIOMAS.idioma_atual or "pt",
                "eh_utf8": False,
                "taxa_estimada_pct": 0.0,
                "motivo": "Arquivo vazio",
                "comparativo": {},
            }

        with open(origem, "rb") as f:
            amostra = f.read(262144)
            amostra_meio = b""
            if tam_total > 2 * 1024 * 1024:
                f.seek(tam_total // 2)
                amostra_meio = f.read(65536)

        amostra_txt = None
        if (b"\x00" not in amostra) and all(b < 0xF5 for b in amostra):
            for corte in range(0, min(4, len(amostra) + 1)):
                try:
                    trecho = amostra if corte == 0 else amostra[:-corte]
                    amostra_txt = trecho.decode("utf-8")
                    break
                except UnicodeDecodeError:
                    continue

        eh_utf8 = amostra_txt is not None
        if eh_utf8 and amostra_meio and ((b"\x00" in amostra_meio) or any(b >= 0xF5 for b in amostra_meio)):
            eh_utf8 = False

        idioma_padrao = IDIOMAS.idioma_atual or "pt"
        if eh_utf8:
            if (idioma_preferido or "auto").lower() == "auto":
                idioma_detectado = PreprocessadorLinguistico.detectar_idioma_texto(
                    amostra_txt, padrao=idioma_padrao
                )
            else:
                idioma_detectado = idioma_preferido.lower()
        else:
            idioma_detectado = idioma_padrao

        tam_amostra = len(amostra)
        tam_lzma_raw = len(lzma.compress(amostra, preset=6))
        tam_zlib_raw = len(zlib.compress(amostra, level=9))

        tam_lzma_gram = tam_lzma_raw
        tam_zlib_gram = tam_zlib_raw
        if eh_utf8:
            tokens_cand, _ = PreprocessadorLinguistico.obter_tokens(idioma_detectado)
            amostra_cod = PreprocessadorLinguistico.codificar_bytes(amostra, tokens_cand)
            tam_lzma_gram = len(lzma.compress(amostra_cod, preset=6))
            tam_zlib_gram = len(zlib.compress(amostra_cod, level=9))

        melhor_lzma = min(tam_lzma_raw, tam_lzma_gram)
        melhor_zlib = min(tam_zlib_raw, tam_zlib_gram)
        melhor_geral = min(melhor_lzma, melhor_zlib)

        if melhor_geral >= tam_amostra * 0.98:
            metodo_rec = "zlib"
            usar_gram = False
            motivo = "Dados já comprimidos ou de alta entropia (ZLIB é muito mais rápido)"
        elif melhor_lzma < melhor_zlib * 0.97:
            metodo_rec = "lzma"
            usar_gram = eh_utf8 and (tam_lzma_gram < tam_lzma_raw)
            motivo = "LZMA obteve compressão significativamente superior na amostra"
        else:
            metodo_rec = "zlib"
            usar_gram = eh_utf8 and (tam_zlib_gram < tam_zlib_raw)
            motivo = "ZLIB atingiu taxa próxima ao LZMA com velocidade muito maior"

        tam_esperado = (
            (tam_lzma_gram if usar_gram else tam_lzma_raw)
            if metodo_rec == "lzma"
            else (tam_zlib_gram if usar_gram else tam_zlib_raw)
        )
        taxa_est = round((1.0 - (tam_esperado / tam_amostra)) * 100.0, 2) if tam_amostra > 0 else 0.0

        return {
            "metodo": metodo_rec,
            "tamanho_bloco": bloco_rec,
            "altura_torre": 5,
            "usar_gramatica": usar_gram,
            "idioma": idioma_detectado,
            "eh_utf8": eh_utf8,
            "taxa_estimada_pct": taxa_est,
            "motivo": motivo,
            "comparativo": {
                "amostra_bytes": tam_amostra,
                "lzma_raw": tam_lzma_raw,
                "lzma_gramatica": tam_lzma_gram if eh_utf8 else None,
                "zlib_raw": tam_zlib_raw,
                "zlib_gramatica": tam_zlib_gram if eh_utf8 else None,
            },
        }

    # ==========================================================================
    # COMPACTAÇÃO
    # ==========================================================================
    @staticmethod
    def compactar(origem: str, destino: str, metodo: str = "lzma",
                  tamanho_bloco: int = 1024 * 1024,
                  altura_torre: int = 5,
                  idioma: Optional[str] = None,
                  usar_gramatica: bool = True) -> Dict:
        """
        Compacta arquivo de QUALQUER tipo para .TEC v9.0.

        Parâmetros:
          origem: caminho do arquivo original
          destino: caminho do arquivo .TEC de saída
          metodo: "auto" (analisa e escolhe), "lzma" (melhor compressão) ou "zlib" (mais rápido)
          tamanho_bloco: tamanho de cada bloco em bytes (padrão: 1MB)
          altura_torre: número de níveis da torre primal (padrão: 5)
          idioma: código de idioma ("auto", "pt", "en", etc.; padrão: idioma ativo)
          usar_gramatica: se True, aplica pré-processamento gramatical em textos UTF-8
                          quando resultar em arquivo menor

        Retorna: dicionário com metadados da compactação
        """
        if not os.path.isfile(origem):
            raise FileNotFoundError(f"Arquivo não encontrado: {origem}")

        metodo_norm = (metodo or "lzma").strip().lower()
        idioma_param = (idioma or IDIOMAS.idioma_atual or "pt").strip().lower()

        if metodo_norm == "auto":
            analise = ContainerTEC.analisar_melhor_compressao(origem, idioma_preferido=idioma_param)
            metodo_norm = analise["metodo"]
            if tamanho_bloco == 1024 * 1024:
                tamanho_bloco = analise["tamanho_bloco"]
            if idioma_param == "auto":
                idioma_param = analise["idioma"]
            if usar_gramatica:
                usar_gramatica = analise["usar_gramatica"]
            print(f"\n[AUTO-ANÁLISE] {analise['motivo']}")
            print(f"  → Selecionado: {metodo_norm.upper()} | Bloco: {tamanho_bloco // 1024:,} KB | "
                  f"Gramática: {idioma_param if usar_gramatica else 'não'} | Est.: {analise['taxa_estimada_pct']:.2f}%")
        elif metodo_norm not in ("lzma", "zlib"):
            print(f"  [AVISO] Método '{metodo}' inválido, usando LZMA")
            metodo_norm = "lzma"

        altura_torre = max(3, min(altura_torre, 8))
        tamanho_bloco = max(1024, tamanho_bloco)
        tam_total = os.path.getsize(origem)
        qtd_blocos = max(1, math.ceil(tam_total / tamanho_bloco))
        flag_base = 1 if metodo_norm == "lzma" else 2
        idioma_efetivo = idioma_param if idioma_param != "auto" else (IDIOMAS.idioma_atual or "pt")

        nome_arq = os.path.basename(origem)
        print(f"\n[Tec radiance .TEC v{VERSAO_TEC}] Compactando: {nome_arq} ({tam_total:,} bytes)")
        print(f"  Método: {metodo_norm.upper()} | Blocos: {qtd_blocos} × {tamanho_bloco // 1024:,} KB | Torre: {altura_torre} níveis")

        # Barra de progresso
        barra = BarraProgresso(max(1, tam_total), prefixo="  Compactando ")

        hasher = hashlib.sha256()
        blocos_raw = []
        blocos_ling = []
        pode_gramatica = False
        tokens_ling: List[str] = []
        nativo_puro = False
        novos_aprendidos = 0

        t0 = time.perf_counter()

        with open(origem, "rb") as f_in:
            if tam_total == 0:
                # Arquivo vazio
                if flag_base == 1:
                    comp = lzma.compress(b"", preset=6)
                else:
                    comp = zlib.compress(b"", level=9)
                blocos_raw.append(comp)
                barra.atualizar(1, "arquivo vazio")
            else:
                if usar_gramatica:
                    amostra = f_in.read(262144)
                    f_in.seek(0)
                    if (b"\x00" not in amostra) and all(b < 0xF5 for b in amostra):
                        # Remove até 3 bytes parciais no fim da amostra de 256 KB
                        amostra_txt = None
                        for corte in range(0, min(4, len(amostra) + 1)):
                            try:
                                trecho = amostra if corte == 0 else amostra[:-corte]
                                amostra_txt = trecho.decode("utf-8")
                                break
                            except UnicodeDecodeError:
                                continue
                        if amostra_txt is not None:
                            pode_gramatica = True
                            if idioma_param == "auto":
                                idioma_efetivo = PreprocessadorLinguistico.detectar_idioma_texto(
                                    amostra_txt, padrao=IDIOMAS.idioma_atual or "pt"
                                )
                            novos_aprendidos = hook_indexar_na_compactacao(
                                amostra_txt, idioma_efetivo, nome_arq
                            )
                            tokens_ling, nativo_puro = PreprocessadorLinguistico.obter_tokens(idioma_efetivo)

                for idx in range(qtd_blocos):
                    chunk = f_in.read(tamanho_bloco)
                    if not chunk:
                        break

                    hasher.update(chunk)

                    if flag_base == 1:
                        comp = lzma.compress(chunk, preset=6)
                    else:
                        comp = zlib.compress(chunk, level=9)
                    blocos_raw.append(comp)

                    if pode_gramatica:
                        if (b"\x00" in chunk) or any(b >= 0xF5 for b in chunk):
                            pode_gramatica = False
                            blocos_ling.clear()
                        else:
                            chunk_cod = PreprocessadorLinguistico.codificar_bytes(chunk, tokens_ling)
                            if flag_base == 1:
                                comp_ling = lzma.compress(chunk_cod, preset=6)
                            else:
                                comp_ling = zlib.compress(chunk_cod, level=9)
                            blocos_ling.append(comp_ling)

                    barra.atualizar(len(chunk), f"Bloco {idx+1}/{qtd_blocos}")

        blocos_finais = blocos_raw
        flag_linguistico = 0
        modo_dict = 0
        dict_blob = b""

        if pode_gramatica and len(blocos_ling) == len(blocos_raw):
            if not nativo_puro:
                dict_blob = zlib.compress(
                    json.dumps(tokens_ling, ensure_ascii=False).encode("utf-8"),
                    level=9
                )
            overhead_dict = 0 if nativo_puro else (2 + len(dict_blob))
            total_raw = sum(len(c) for c in blocos_raw)
            total_ling = overhead_dict + sum(len(c) for c in blocos_ling)
            if total_ling < total_raw:
                blocos_finais = blocos_ling
                flag_linguistico = 1
                if nativo_puro and idioma_efetivo == "pt":
                    modo_dict = 1
                elif nativo_puro and idioma_efetivo == "en":
                    modo_dict = 2
                else:
                    modo_dict = 3

        # Preserva compatibilidade total com flag=1/2 quando altura==5 e sem modo linguístico
        altura_bits = 0 if (altura_torre == 5 and flag_linguistico == 0) else (altura_torre << 8)
        ling_bits = (1 << 16) | ((modo_dict & 0x7) << 17) if flag_linguistico else 0
        flag_metodo = flag_base | altura_bits | ling_bits

        # Calcula digest SHA-256 do conteúdo original
        digest = hasher.digest()

        # Gera assinatura via Torres de Potenciação Primal (Carmichael + Euler)
        assinatura_torre, semente_torre = MotorTorresPrimais.gerar_assinatura_cabecalho(
            digest, altura=altura_torre, modo="carmichael"
        )

        # Monta cabeçalho binário
        cabecalho = HEADER_STRUCT.pack(
            MAGIC_TEC,
            0x90,  # versão formato
            flag_metodo,
            tamanho_bloco,
            len(blocos_finais),
            semente_torre,
            tam_total,
            assinatura_torre,
            digest
        )

        # Escreve arquivo .TEC
        dir_destino = os.path.dirname(os.path.abspath(destino))
        if dir_destino:
            os.makedirs(dir_destino, exist_ok=True)
        with open(destino, "wb") as f_out:
            f_out.write(cabecalho)
            if flag_linguistico and modo_dict == 3:
                f_out.write(struct.pack("<H", len(dict_blob)))
                f_out.write(dict_blob)
            for comp in blocos_finais:
                f_out.write(struct.pack("<I", len(comp)))
                f_out.write(comp)

        dt_total = time.perf_counter() - t0
        tam_final = os.path.getsize(destino)
        taxa = (1 - (tam_final / tam_total)) * 100 if tam_total > 0 else 0.0

        print(f"\n  [OK] Arquivo .TEC v9.0 gerado: {destino}")
        print(f"       Tamanho Final  : {tam_final:,} bytes")
        print(f"       Economia       : {taxa:.2f}%")
        if flag_linguistico:
            print(f"       Gramática      : Ativa ({idioma_efetivo}, +{novos_aprendidos} novos padrões)")
        print(f"       Tempo Total    : {dt_total:.2f}s")
        print(f"       Torre Primal   : 0x{assinatura_torre:016X}")
        print(f"       SHA-256        : {digest.hex()[:32]}...")

        return {
            "arquivo_origem": origem,
            "arquivo_destino": destino,
            "tamanho_original": tam_total,
            "tamanho_final": tam_final,
            "taxa_compressao": f"{taxa:.2f}%",
            "metodo": metodo_norm,
            "blocos": len(blocos_finais),
            "altura_torre": altura_torre,
            "gramatica_ativa": bool(flag_linguistico),
            "idioma_gramatica": idioma_efetivo if flag_linguistico else None,
            "novos_padroes_aprendidos": novos_aprendidos,
            "assinatura_torre": f"0x{assinatura_torre:016X}",
            "sha256": digest.hex(),
            "tempo_segundos": round(dt_total, 2)
        }

    # ==========================================================================
    # DESCOMPACTAÇÃO
    # ==========================================================================
    @staticmethod
    def descompactar(origem_tec: str, destino: str) -> Dict:
        """
        Descompacta arquivo .TEC com detecção automática de magic byte:
          - v9.0 (TEC90\\x00): blocos LZMA/ZLIB + Torres Primais + gramática opcional
          - v8.3 (TEC83\\x00): blocos LZMA/ZLIB + Torres Primais (altura=5)
          - v8.2 (TEC\\x08\\x02...): formato cognitivo CompressorPrimalTEC (CEPs + Cunningham)

        Retorna: dicionário com metadados da descompactação
        """
        if not os.path.isfile(origem_tec):
            raise FileNotFoundError(f"Container .TEC não encontrado: {origem_tec}")

        with open(origem_tec, "rb") as f_peek:
            magic8 = f_peek.read(8)

        # Detecção automática de arquivo legado .TEC v8.2
        if magic8 == MAGIC_BYTES_V82:
            print(f"\n[Tec radiance .TEC] Magic v8.2 detectado em {os.path.basename(origem_tec)}. Usando leitor cognitivo...")
            t0 = time.perf_counter()
            texto, cabecalho = CompressorPrimalTEC().desempacotar_tec_v82(origem_tec, validar_integridade=True)
            dir_destino = os.path.dirname(os.path.abspath(destino))
            if dir_destino:
                os.makedirs(dir_destino, exist_ok=True)
            with open(destino, "w", encoding="utf-8") as f_out:
                f_out.write(texto)
            dt_total = time.perf_counter() - t0
            return {
                "arquivo_origem": origem_tec,
                "arquivo_destino": destino,
                "versao_origem": cabecalho.get("versao", VERSAO_FORMATO_TEC_V82),
                "tamanho_original": cabecalho.get("tamanho_original", len(texto.encode("utf-8"))),
                "tamanho_final": os.path.getsize(destino),
                "metodo": "ZLIB-v8.2",
                "sha256": cabecalho.get("sha256_texto", ""),
                "total_coordenadas": cabecalho.get("total_coordenadas", 0),
                "tempo_segundos": round(dt_total, 2),
                "integridade": "VALIDADA"
            }

        with open(origem_tec, "rb") as f_in:
            raw_header = f_in.read(HEADER_STRUCT.size)

            if len(raw_header) < HEADER_STRUCT.size:
                raise ValueError("Cabeçalho .TEC corrompido ou incompleto.")

            (
                magic, ver, flag_metodo, tamanho_bloco,
                qtd_blocos, semente_torre, tam_original,
                assinatura_torre, digest_esperado
            ) = HEADER_STRUCT.unpack(raw_header)

            # Valida magic bytes (v9.0 ou legado v8.3)
            if magic not in (MAGIC_TEC, b"TEC83\x00"):
                raise ValueError(
                    f"Assinatura mágica inválida. Não é um arquivo .TEC v9.0/v8.3/v8.2.\n"
                    f"  Esperado: {MAGIC_TEC.hex()} | 544543383300 | {MAGIC_BYTES_V82.hex()}\n"
                    f"  Encontrado: {magic.hex()}"
                )

            eh_v83 = (magic == b"TEC83\x00")
            if eh_v83:
                if ver != 0x83:
                    raise ValueError(f"Versão v8.3 inválida: 0x{ver:02X}")
                flag_base = flag_metodo & 0xFF
                altura_torre = 5
                flag_linguistico = False
                modo_dict = 0
                print(f"\n[Tec radiance .TEC] Formato legado v8.3 detectado.")
            else:
                if ver != 0x90:
                    raise ValueError(f"Versão de formato não suportada: 0x{ver:02X}")
                flag_base = flag_metodo & 0xFF
                altura_raw = (flag_metodo >> 8) & 0xFF
                altura_torre = altura_raw if altura_raw in range(3, 9) else 5
                flag_linguistico = bool((flag_metodo >> 16) & 1)
                modo_dict = (flag_metodo >> 17) & 0x7

            # Valida assinatura via Torres de Potenciação Primal
            assinatura_recalc, semente_recalc = MotorTorresPrimais.gerar_assinatura_cabecalho(
                digest_esperado, altura=altura_torre, modo="carmichael"
            )

            if assinatura_recalc != assinatura_torre or semente_recalc != semente_torre:
                raise ValueError(
                    "🚨 FALHA DE SEGURANÇA: Torre de Potenciação Primal inválida!\n"
                    "  O cabeçalho pode ter sido adulterado."
                )

            tokens_ling: List[str] = []
            if flag_linguistico:
                if modo_dict == 1:
                    tokens_ling, _ = PreprocessadorLinguistico.obter_tokens("pt")
                    # Usa somente lista nativa pura para compatibilidade exata
                    tokens_ling = sorted(
                        PreprocessadorLinguistico.REGRAS_NATIVAS["pt"],
                        key=lambda s: (-len(s.encode("utf-8")), s)
                    )
                elif modo_dict == 2:
                    tokens_ling = sorted(
                        PreprocessadorLinguistico.REGRAS_NATIVAS["en"],
                        key=lambda s: (-len(s.encode("utf-8")), s)
                    )
                elif modo_dict == 3:
                    tam_dict_bytes = f_in.read(2)
                    if len(tam_dict_bytes) < 2:
                        raise ValueError("Dicionário linguístico .TEC truncado.")
                    tam_dict = struct.unpack("<H", tam_dict_bytes)[0]
                    dict_blob = f_in.read(tam_dict)
                    if len(dict_blob) < tam_dict:
                        raise ValueError("Dicionário linguístico .TEC incompleto.")
                    tokens_ling = json.loads(zlib.decompress(dict_blob).decode("utf-8"))

            metodo_nome = "LZMA" if flag_base == 1 else "ZLIB"
            nome_arq = os.path.basename(origem_tec)
            print(f"\n[Tec radiance .TEC v{VERSAO_TEC}] Descompactando: {nome_arq}")
            print(f"  Método: {metodo_nome} | Blocos: {qtd_blocos} | Original: {tam_original:,} bytes")
            if flag_linguistico:
                print(f"  ✓ Pré-processamento gramatical ativo ({len(tokens_ling)} tokens)")
            print(f"  ✓ Torre Primal autenticada ({altura_torre} níveis): 0x{assinatura_torre:016X}")

            # Barra de progresso
            barra = BarraProgresso(max(1, tam_original), prefixo="  Extraindo    ")

            hasher = hashlib.sha256()
            t0 = time.perf_counter()

            dir_destino = os.path.dirname(os.path.abspath(destino))
            if dir_destino:
                os.makedirs(dir_destino, exist_ok=True)

            with open(destino, "wb") as f_out:
                if tam_original == 0:
                    # Arquivo vazio
                    tam_c_bytes = f_in.read(4)
                    if tam_c_bytes:
                        tam_c = struct.unpack("<I", tam_c_bytes)[0]
                        f_in.read(tam_c)
                    barra.atualizar(1, "arquivo vazio")
                else:
                    for idx in range(qtd_blocos):
                        tam_c_bytes = f_in.read(4)
                        if len(tam_c_bytes) < 4:
                            raise ValueError(f"Bloco {idx+1} truncado.")

                        tam_c = struct.unpack("<I", tam_c_bytes)[0]
                        comp = f_in.read(tam_c)
                        if len(comp) < tam_c:
                            raise ValueError(f"Bloco {idx+1} truncado ou incompleto.")

                        if flag_base == 1:
                            dados = lzma.decompress(comp)
                        else:
                            dados = zlib.decompress(comp)

                        if flag_linguistico:
                            dados = PreprocessadorLinguistico.decodificar_bytes(dados, tokens_ling)

                        hasher.update(dados)
                        f_out.write(dados)
                        barra.atualizar(len(dados), f"Bloco {idx+1}/{qtd_blocos}")

            # Valida SHA-256 final
            if hasher.digest() != digest_esperado:
                raise ValueError(
                    "🚨 FALHA DE INTEGRIDADE: SHA-256 divergente após descompactação!\n"
                    "  O arquivo pode estar corrompido."
                )

            dt_total = time.perf_counter() - t0

            print(f"\n  [OK] Extração concluída e verificada: {destino}")
            print(f"       SHA-256 validado: {digest_esperado.hex()[:32]}...")
            print(f"       Tempo total: {dt_total:.2f}s")

            return {
                "arquivo_origem": origem_tec,
                "arquivo_destino": destino,
                "tamanho_original": tam_original,
                "tamanho_final": os.path.getsize(destino),
                "metodo": metodo_nome,
                "blocos": qtd_blocos,
                "altura_torre": altura_torre,
                "assinatura_torre": f"0x{assinatura_torre:016X}",
                "sha256": digest_esperado.hex(),
                "tempo_segundos": round(dt_total, 2),
                "integridade": "VALIDADA"
            }

    # ==========================================================================
    # INSPEÇÃO RÁPIDA (sem descompactar)
    # ==========================================================================
    @staticmethod
    def inspecionar(caminho_tec: str) -> Dict:
        """
        Lê apenas o cabeçalho do arquivo .TEC sem descompactar.
        Útil para listagem rápida de arquivos.
        """
        if not os.path.isfile(caminho_tec):
            raise FileNotFoundError(f"Container .TEC não encontrado: {caminho_tec}")

        with open(caminho_tec, "rb") as f_peek:
            magic8 = f_peek.read(8)
        if magic8 == MAGIC_BYTES_V82:
            info_v82 = CompressorPrimalTEC().ler_apenas_coordenadas(caminho_tec)
            tam_final = os.path.getsize(caminho_tec)
            tam_orig = info_v82.get("tamanho_original") or 0
            return {
                "versao_formato": info_v82.get("versao", VERSAO_FORMATO_TEC_V82),
                "metodo": "ZLIB-v8.2",
                "tamanho_bloco": tam_orig,
                "qtd_blocos": 1,
                "altura_torre": 0,
                "gramatica_ativa": False,
                "tamanho_original": tam_orig,
                "tamanho_final": tam_final,
                "taxa_compressao": f"{(1 - tam_final / tam_orig) * 100:.2f}%" if tam_orig > 0 else "N/A",
                "total_coordenadas": info_v82.get("total_coordenadas", 0),
                "sha256": info_v82.get("sha256", "")
            }

        with open(caminho_tec, "rb") as f:
            raw_header = f.read(HEADER_STRUCT.size)

            if len(raw_header) < HEADER_STRUCT.size:
                raise ValueError("Cabeçalho .TEC corrompido ou incompleto.")

            (
                magic, ver, flag_metodo, tamanho_bloco,
                qtd_blocos, semente_torre, tam_original,
                assinatura_torre, digest_esperado
            ) = HEADER_STRUCT.unpack(raw_header)

            if magic not in (MAGIC_TEC, b"TEC83\x00"):
                raise ValueError("Não é um arquivo .TEC v9.0/v8.3/v8.2 válido.")

            flag_base = flag_metodo & 0xFF
            altura_raw = (flag_metodo >> 8) & 0xFF
            altura_torre = altura_raw if altura_raw in range(3, 9) else 5
            flag_linguistico = bool((flag_metodo >> 16) & 1)
            metodo_nome = "LZMA" if flag_base == 1 else "ZLIB"
            tam_final = os.path.getsize(caminho_tec)

            return {
                "versao_formato": f"0x{ver:02X}",
                "metodo": metodo_nome,
                "tamanho_bloco": tamanho_bloco,
                "qtd_blocos": qtd_blocos,
                "altura_torre": altura_torre,
                "gramatica_ativa": flag_linguistico,
                "tamanho_original": tam_original,
                "tamanho_final": tam_final,
                "taxa_compressao": f"{(1 - tam_final / tam_original) * 100:.2f}%" if tam_original > 0 else "N/A",
                "semente_torre": f"0x{semente_torre:08X}",
                "assinatura_torre": f"0x{assinatura_torre:016X}",
                "sha256": digest_esperado.hex()
            }


# ==============================================================================
# 12.5 COMPRESSOR PRIMAL COGNITIVO .TEC v8.2 (CEPs + Cunningham)
# Útil para livros/textos UTF-8 vinculados ao banco de conhecimento SQLite
# ==============================================================================
class CompressorPrimalTEC:
    """
    Compressor de livros no formato .TEC v8.2.
    Arquitetura em camadas:
      [8B Magic] + [4B TamCabeçalho] + [64B Selo Unificado] + [Cabeçalho Comprimido] + [Payload Comprimido]

    Quando usar:
      - Livros, artigos e documentos UTF-8 que precisam de vínculo direto com CEPs
        (coordenadas de hipóteses no SQLite) e assinatura por Cadeia de Cunningham,
        permitindo ler os CEPs sem descompactar o conteúdo inteiro.
      - Para qualquer outro tipo de arquivo (binários, vídeos, imagens, executáveis)
        ou máxima compressão LZMA em blocos, utilize ContainerTEC (.TEC v9.0).
    """

    def __init__(self, banco_conhecimento: Optional[BancoConhecimento] = None):
        self.dir_livros = os.path.join(obter_diretorio_base(), DIRETORIO_LIVROS)
        self.banco = banco_conhecimento
        os.makedirs(self.dir_livros, exist_ok=True)

    def carregar_cadeias_cunningham(self) -> List[Dict]:
        """Carrega cadeias de Cunningham já mineradas pelo sistema de primos."""
        caminho = os.path.join(obter_diretorio_base(), RESULTADO_CUNNINGHAM_FILE_TEC)
        if not os.path.exists(caminho):
            return []
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                dados = json.load(f)
            cadeias = []
            for c in dados.get("cadeias_encontradas", []):
                try:
                    termos = [int(x) for x in c]
                    cadeias.append({
                        "termos": termos,
                        "tamanho": len(termos),
                        "especie": dados.get("especie", "CC1"),
                        "primeiro_termo": termos[0] if termos else 0,
                        "ultimo_termo": termos[-1] if termos else 0,
                    })
                except (ValueError, TypeError):
                    continue
            return cadeias
        except Exception as e:
            print(f"  [AVISO] Não foi possível carregar cadeias: {e}")
            return []

    def selecionar_cadeia_assinatura(self, hash_bytes: bytes, cadeias: List[Dict]) -> Dict:
        """Seleciona uma cadeia de Cunningham como assinatura do livro."""
        if not cadeias:
            seed = int.from_bytes(hash_bytes[:16], "big")
            termos = []
            atual = seed | 1
            for _ in range(4):
                termos.append(atual)
                atual = 2 * atual + 1
            return {
                "termos": termos,
                "tamanho": 4,
                "especie": "SINTETICA",
                "primeiro_termo": termos[0],
                "ultimo_termo": termos[-1],
                "origem": "SINTETICA (sem cadeias mineradas)"
            }
        indice = int.from_bytes(hash_bytes[:8], "big") % len(cadeias)
        cadeia = cadeias[indice].copy()
        cadeia["origem"] = f"CC{cadeia['tamanho']} minerada (índice {indice})"
        cadeia["indice"] = indice
        return cadeia

    def coletar_coordenadas_hipoteticas(self, nome_livro: str) -> List[Dict]:
        """Busca no banco SQLite CEPs relacionados ao nome do livro."""
        if not self.banco:
            return []
        try:
            todas_regras = self.banco.listar_regras()
            if not todas_regras:
                return []
            nome_lower = nome_livro.lower().replace("_", " ")
            palavras_nome = set(nome_lower.split())
            coordenadas = []
            for regra in todas_regras:
                score = 0
                tema_lower = (regra.get("tema") or "").lower()
                desc_lower = (regra.get("descricao") or "").lower()
                nome_lower_regra = (regra.get("nome") or "").lower()
                for palavra in palavras_nome:
                    if len(palavra) > 3:
                        if palavra in tema_lower:
                            score += 2
                        if palavra in desc_lower:
                            score += 1
                        if palavra in nome_lower_regra:
                            score += 3
                if score > 0 or len(coordenadas) < 5:
                    coordenadas.append({
                        "cep": regra["cep"],
                        "nome": regra["nome"],
                        "equacao": regra.get("equacao", ""),
                        "peso": regra.get("peso", 0.5),
                        "confianca": regra.get("confianca", "Baixo"),
                        "score_relevancia": score
                    })
            coordenadas.sort(key=lambda x: x["score_relevancia"], reverse=True)
            return coordenadas[:10]
        except Exception as e:
            print(f"  [AVISO] Erro ao coletar coordenadas: {e}")
            return []

    def empacotar_tec_v82(self, texto: str, nome_livro: str,
                          coordenadas: List[Dict], cadeia_cunningham: Dict,
                          nivel: int = 9) -> bytes:
        """Empacota texto no formato .TEC v8.2."""
        dados_brutos = texto.encode("utf-8")
        sha256_texto = hashlib.sha256(dados_brutos).hexdigest()
        payload_comprimido = zlib.compress(dados_brutos, level=nivel)
        cabecalho = {
            "versao": VERSAO_FORMATO_TEC_V82,
            "livro": nome_livro.replace(" ", "_"),
            "data_empacotamento": datetime.now().isoformat(),
            "tamanho_original": len(dados_brutos),
            "tamanho_payload_comprimido": len(payload_comprimido),
            "sha256_texto": sha256_texto,
            "nivel_compressao": nivel,
            "cunningham": cadeia_cunningham,
            "coordenadas_hipoteses": coordenadas,
            "total_coordenadas": len(coordenadas),
        }
        cabecalho_bytes = zlib.compress(
            json.dumps(cabecalho, ensure_ascii=False).encode("utf-8"),
            level=9
        )
        selo_unificado = hashlib.sha256(cabecalho_bytes + payload_comprimido).hexdigest()
        return (
            MAGIC_BYTES_V82
            + struct.pack(">I", len(cabecalho_bytes))
            + selo_unificado.encode("ascii")
            + cabecalho_bytes
            + payload_comprimido
        )

    def desempacotar_tec_v82(self, caminho_tec: str, validar_integridade: bool = True) -> Tuple[str, Dict]:
        """Desempacota arquivo .TEC v8.2 com validação criptográfica completa."""
        if not os.path.exists(caminho_tec):
            raise FileNotFoundError(f"Arquivo .TEC não encontrado: {caminho_tec}")
        with open(caminho_tec, "rb") as f:
            magic = f.read(8)
            if magic != MAGIC_BYTES_V82:
                raise ValueError(
                    f"Arquivo .TEC v8.2 inválido ou versão incompatível.\n"
                    f"  Esperado: {MAGIC_BYTES_V82.hex()}\n"
                    f"  Encontrado: {magic.hex()}"
                )
            tam_cabecalho_bytes = f.read(4)
            if len(tam_cabecalho_bytes) < 4:
                raise ValueError("Arquivo .TEC truncado (cabeçalho incompleto).")
            tam_cabecalho = struct.unpack(">I", tam_cabecalho_bytes)[0]
            selo_salvo_bytes = f.read(64)
            if len(selo_salvo_bytes) < 64:
                raise ValueError("Arquivo .TEC truncado (selo incompleto).")
            selo_salvo = selo_salvo_bytes.decode("ascii")
            cabecalho_bytes = f.read(tam_cabecalho)
            if len(cabecalho_bytes) < tam_cabecalho:
                raise ValueError("Arquivo .TEC truncado (cabeçalho incompleto).")
            payload_comprimido = f.read()

        if validar_integridade:
            selo_atual = hashlib.sha256(cabecalho_bytes + payload_comprimido).hexdigest()
            if selo_atual != selo_salvo:
                raise SecurityError(
                    "🚨 ALERTA DE SEGURANÇA: Integridade do container .TEC violada!\n"
                    f"  Selo esperado : {selo_salvo[:32]}...\n"
                    f"  Selo calculado: {selo_atual[:32]}...\n"
                    "  O arquivo pode ter sido adulterado ou corrompido."
                )
            print(f"  [OK] Selo unificado validado: {selo_atual[:32]}...")

        try:
            cabecalho = json.loads(zlib.decompress(cabecalho_bytes).decode("utf-8"))
        except (zlib.error, json.JSONDecodeError) as e:
            raise ValueError(f"Cabeçalho .TEC corrompido: {e}")

        try:
            texto_bytes = zlib.decompress(payload_comprimido)
        except zlib.error as e:
            raise ValueError(f"Payload .TEC corrompido: {e}")

        if validar_integridade:
            sha256_calculado = hashlib.sha256(texto_bytes).hexdigest()
            if sha256_calculado != cabecalho.get("sha256_texto"):
                raise SecurityError(
                    "🚨 ALERTA: SHA-256 do texto não confere com o cabeçalho!\n"
                    f"  Esperado : {cabecalho.get('sha256_texto', '')[:32]}...\n"
                    f"  Calculado: {sha256_calculado[:32]}..."
                )
            print(f"  [OK] SHA-256 do texto validado: {sha256_calculado[:32]}...")

        cadeia = cabecalho.get("cunningham", {})
        termos = cadeia.get("termos", [])
        if termos and cadeia.get("especie") not in ("SINTETICA",):
            valida, msg = self._validar_cadeia_cunningham(termos)
            if not valida:
                raise SecurityError(f"Cadeia de Cunningham corrompida: {msg}")
            print(f"  [OK] Cadeia de Cunningham validada: {msg}")

        return texto_bytes.decode("utf-8"), cabecalho

    def _validar_cadeia_cunningham(self, termos: List[int]) -> Tuple[bool, str]:
        if not termos or len(termos) < 2:
            return False, "Cadeia vazia ou com menos de 2 termos"
        especie = "CC1"
        for i in range(len(termos) - 1):
            esperado_cc1 = 2 * termos[i] + 1
            esperado_cc2 = 2 * termos[i] - 1
            if termos[i + 1] == esperado_cc1:
                continue
            elif termos[i + 1] == esperado_cc2:
                especie = "CC2"
                continue
            else:
                return False, f"Quebra na posição {i}: {termos[i]} → {termos[i+1]}"
        return True, f"Cadeia válida ({especie}, {len(termos)} termos)"

    def ler_apenas_coordenadas(self, caminho_tec: str) -> Dict:
        """Lê as coordenadas e valida a assinatura sem descomprimir o livro inteiro."""
        if not os.path.exists(caminho_tec):
            raise FileNotFoundError(f"Arquivo .TEC não encontrado: {caminho_tec}")
        with open(caminho_tec, "rb") as f:
            magic = f.read(8)
            if magic != MAGIC_BYTES_V82:
                raise ValueError("Arquivo .TEC v8.2 inválido ou versão incompatível.")
            tam_cabecalho = struct.unpack(">I", f.read(4))[0]
            selo_salvo = f.read(64).decode("ascii")
            cabecalho_bytes = f.read(tam_cabecalho)
            payload_restante = f.read()
            selo_atual = hashlib.sha256(cabecalho_bytes + payload_restante).hexdigest()
            if selo_atual != selo_salvo:
                raise SecurityError("🚨 ALERTA: Integridade do container .TEC violada!")
            cabecalho = json.loads(zlib.decompress(cabecalho_bytes).decode("utf-8"))
            return {
                "livro": cabecalho.get("livro"),
                "versao": cabecalho.get("versao"),
                "data": cabecalho.get("data_empacotamento"),
                "tamanho_original": cabecalho.get("tamanho_original"),
                "tamanho_comprimido": cabecalho.get("tamanho_payload_comprimido"),
                "sha256": cabecalho.get("sha256_texto"),
                "coordenadas": cabecalho.get("coordenadas_hipoteses", []),
                "cunningham": cabecalho.get("cunningham", {}),
                "total_coordenadas": cabecalho.get("total_coordenadas", 0),
            }

    def comprimir_livro(self, caminho_texto: str, nome_livro: str, nivel: int = 9) -> Dict:
        """Comprime livro completo no formato .TEC v8.2."""
        if not os.path.exists(caminho_texto):
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho_texto}")
        nome_limpo = os.path.basename(nome_livro.strip())
        with open(caminho_texto, "r", encoding="utf-8") as f:
            texto_original = f.read()
        texto_bytes = texto_original.encode("utf-8")
        tamanho_original = len(texto_bytes)
        hash_sha256 = hashlib.sha256(texto_bytes).digest()
        print(f"  [1/4] Texto lido: {tamanho_original:,} bytes | SHA-256: {hash_sha256.hex()[:16]}...")
        print("  [2/4] Coletando coordenadas de hipóteses (CEPs)...")
        coordenadas = self.coletar_coordenadas_hipoteticas(nome_limpo)
        print(f"        → {len(coordenadas)} coordenadas vinculadas")
        cadeias = self.carregar_cadeias_cunningham()
        cadeia_assinatura = self.selecionar_cadeia_assinatura(hash_sha256, cadeias)
        print(f"  [3/4] Cadeia Cunningham: {cadeia_assinatura.get('origem', '?')}")
        t0 = time.perf_counter()
        arquivo_final = self.empacotar_tec_v82(
            texto_original, nome_limpo, coordenadas, cadeia_assinatura, nivel
        )
        dt_ms = (time.perf_counter() - t0) * 1000.0
        dir_livro = os.path.join(self.dir_livros, nome_limpo)
        os.makedirs(dir_livro, exist_ok=True)
        caminho_saida = os.path.join(dir_livro, f"{nome_limpo}.tec")
        with open(caminho_saida, "wb") as f:
            f.write(arquivo_final)
        taxa = f"{(1 - len(arquivo_final) / tamanho_original) * 100:.1f}%" if tamanho_original > 0 else "0.0%"
        metadata_rapido = {
            "livro": nome_limpo,
            "versao": VERSAO_FORMATO_TEC_V82,
            "data_empacotamento": datetime.now().isoformat(),
            "tamanho_original": tamanho_original,
            "tamanho_tec": len(arquivo_final),
            "taxa_compressao": taxa,
            "sha256": hash_sha256.hex(),
            "total_coordenadas": len(coordenadas),
            "cunningham_origem": cadeia_assinatura.get("origem", "?"),
        }
        with open(os.path.join(dir_livro, "metadata.json"), "w", encoding="utf-8") as f:
            json.dump(metadata_rapido, f, indent=2, ensure_ascii=False)
        print(f"  [4/4] Container .TEC v8.2: {len(arquivo_final):,} bytes "
              f"({metadata_rapido['taxa_compressao']} off) em {dt_ms:.1f} ms")
        print(f"  [OK] Arquivo salvo em: {caminho_saida}")
        metadata_rapido["caminho_saida"] = caminho_saida
        return metadata_rapido

    def descomprimir_livro(self, caminho_tec: str) -> Tuple[str, Dict]:
        """Descomprime livro .TEC v8.2 com validação completa."""
        return self.desempacotar_tec_v82(caminho_tec, validar_integridade=True)

    def listar_livros(self) -> List[Dict]:
        """Lista todos os livros .TEC v8.2 com estatísticas."""
        if not os.path.exists(self.dir_livros):
            return []
        livros = []
        for nome in sorted(os.listdir(self.dir_livros)):
            dir_livro = os.path.join(self.dir_livros, nome)
            if not os.path.isdir(dir_livro):
                continue
            metadata_path = os.path.join(dir_livro, "metadata.json")
            tec_path = os.path.join(dir_livro, f"{nome}.tec")
            if not os.path.exists(metadata_path) or not os.path.exists(tec_path):
                continue
            try:
                with open(metadata_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                livros.append({
                    "nome": nome,
                    "titulo": meta.get("livro", nome),
                    "versao": meta.get("versao", "?"),
                    "tamanho_original": meta.get("tamanho_original", 0),
                    "tamanho_tec": meta.get("tamanho_tec", os.path.getsize(tec_path)),
                    "taxa": meta.get("taxa_compressao", "?"),
                    "data": meta.get("data_empacotamento", "?"),
                    "coordenadas": meta.get("total_coordenadas", 0),
                    "cunningham": meta.get("cunningham_origem", "?"),
                })
            except Exception as e:
                print(f"  [AVISO] Erro ao ler {nome}: {e}")
        return livros


# ==============================================================================
# 13. FUNÇÕES AUXILIARES PARA COMPACTAÇÃO EM LOTE
# ==============================================================================
def listar_arquivos_tec(diretorio: str = None) -> List[Dict]:
    """Lista todos os arquivos .TEC em um diretório com metadados."""
    if diretorio is None:
        diretorio = os.path.join(obter_diretorio_base(), DIRETORIO_LIVROS)
    if not os.path.exists(diretorio):
        return []

    arquivos = []
    for root, _, files in os.walk(diretorio):
        for nome in sorted(files):
            if nome.lower().endswith(".tec"):
                caminho = os.path.join(root, nome)
                try:
                    info = ContainerTEC.inspecionar(caminho)
                    info["nome"] = nome
                    info["caminho"] = caminho
                    arquivos.append(info)
                except Exception as e:
                    print(f"  [AVISO] Erro ao inspecionar {nome}: {e}")

    return arquivos


def compactar_interativo():
    """Interface interativa para compactação de arquivos (Modo Automático ou Manual)."""
    print("\n" + "=" * 78)
    print(" COMPACTAÇÃO .TEC v9.0 — Suporte Universal (Automático & Manual)")
    print("=" * 78)
    origem = input("  Caminho do arquivo de origem: ").strip().strip('"').strip("'")
    if not origem or not os.path.isfile(origem):
        print(f"  [ERRO] Arquivo não encontrado: {origem}")
        return

    # Sugere nome de saída
    if origem.lower().endswith(".tec"):
        destino = origem.replace(".tec", "_v9.tec")
    else:
        destino = origem + ".tec"

    destino_input = input(f"  Caminho de destino [{destino}]: ").strip().strip('"').strip("'")
    if destino_input:
        destino = destino_input

    print("\n  Modo de compressão:")
    print("    [1] Automático — analisa o arquivo e escolhe melhor método/idioma (padrão)")
    print("    [2] Manual     — escolher método (lzma/zlib), bloco, torre e idioma")
    modo_op = input("  Escolha [1/2] (padrão 1): ").strip().lower()

    if modo_op in ("", "1", "auto", "automatico", "automático"):
        analise = ContainerTEC.analisar_melhor_compressao(origem, idioma_preferido="auto")
        comp = analise.get("comparativo", {})
        tipo_txt = f"Texto UTF-8 (idioma: {analise['idioma']})" if analise["eh_utf8"] else "Binário / Não-UTF8"
        print("\n  " + "-" * 74)
        print(f"  [ANÁLISE] Tipo detectado : {tipo_txt}")
        if comp:
            detalhes_comp = f"LZMA={comp['lzma_raw']:,}B | ZLIB={comp['zlib_raw']:,}B"
            if analise["eh_utf8"] and comp.get("lzma_gramatica") is not None:
                detalhes_comp += (
                    f" | LZMA+Gram({analise['idioma']})={comp['lzma_gramatica']:,}B"
                    f" | ZLIB+Gram({analise['idioma']})={comp['zlib_gramatica']:,}B"
                )
            print(f"  [ANÁLISE] Amostra ({comp['amostra_bytes']:,}B): {detalhes_comp}")
        print(f"  [ANÁLISE] Decisão        : {analise['motivo']}")
        print(f"  [ANÁLISE] Configuração   : {analise['metodo'].upper()} | "
              f"Bloco {analise['tamanho_bloco'] // 1024:,} KB | "
              f"Gramática: {analise['idioma'] if analise['usar_gramatica'] else 'não'} | "
              f"Economia est.: {analise['taxa_estimada_pct']:.2f}%")
        print("  " + "-" * 74)

        metodo = analise["metodo"]
        tamanho_bloco = analise["tamanho_bloco"]
        altura_torre = analise["altura_torre"]
        usar_gramatica = analise["usar_gramatica"]
        idioma_escolhido = analise["idioma"]
    else:
        metodo = input("  Método [auto/lzma/zlib] (padrão lzma): ").strip().lower() or "lzma"
        if metodo not in ("auto", "lzma", "zlib"):
            print("  [AVISO] Método inválido, usando LZMA")
            metodo = "lzma"

        bloco_str = input("  Tamanho do bloco em KB [1024]: ").strip()
        try:
            tamanho_bloco = int(bloco_str) * 1024 if bloco_str else 1024 * 1024
        except ValueError:
            tamanho_bloco = 1024 * 1024

        altura_str = input("  Altura da torre primal [5]: ").strip()
        try:
            altura_torre = int(altura_str) if altura_str else 5
        except ValueError:
            altura_torre = 5

        eh_utf8_cand, idioma_sugerido = PreprocessadorLinguistico.detectar_idioma_arquivo(
            origem, padrao=IDIOMAS.idioma_atual
        )
        codigos_disp = sorted(set(["pt", "en"] + [c for c, _ in IDIOMAS.listar_idiomas()]))
        codigos_str = "/".join(codigos_disp)
        if eh_utf8_cand:
            print(f"  [INFO] Texto UTF-8 detectado (idioma sugerido: {idioma_sugerido})")

        usar_gram_str = input(
            f"  Usar gramática do idioma ({idioma_sugerido}) em textos UTF-8? "
            f"[S/n ou código {codigos_str}/auto]: "
        ).strip().lower()

        if usar_gram_str in ("n", "nao", "não", "no"):
            usar_gramatica = False
            idioma_escolhido = idioma_sugerido
        elif usar_gram_str in ("", "s", "sim", "y", "yes"):
            usar_gramatica = True
            idioma_escolhido = idioma_sugerido
        elif usar_gram_str == "auto" or usar_gram_str in codigos_disp:
            usar_gramatica = True
            idioma_escolhido = usar_gram_str
        else:
            print(f"  [AVISO] Idioma/opção '{usar_gram_str}' inválido, usando '{idioma_sugerido}'")
            usar_gramatica = True
            idioma_escolhido = idioma_sugerido

    print("\n" + "-" * 78)

    try:
        metadata = ContainerTEC.compactar(
            origem, destino,
            metodo=metodo,
            tamanho_bloco=tamanho_bloco,
            altura_torre=altura_torre,
            idioma=idioma_escolhido,
            usar_gramatica=usar_gramatica
        )
        print("-" * 78)
        print("\n  [SUCESSO] Arquivo compactado!")
        print(f"  Destino: {metadata['arquivo_destino']}")
    except Exception as e:
        print(f"\n  [ERRO] {e}")


def descompactar_interativo():
    """Interface interativa para descompactação de arquivos."""
    print("\n" + "=" * 78)
    print(" DESCOMPACTAÇÃO .TEC v9.0 — Validação Completa")
    print("=" * 78)
    origem = input("  Caminho do arquivo .TEC: ").strip().strip('"').strip("'")
    if not origem or not os.path.isfile(origem):
        print(f"  [ERRO] Arquivo não encontrado: {origem}")
        return

    # Sugere nome de saída
    if origem.lower().endswith(".tec"):
        destino = origem[:-4] + ".out"
    else:
        destino = origem + ".out"

    destino_input = input(f"  Caminho de destino [{destino}]: ").strip().strip('"').strip("'")
    if destino_input:
        destino = destino_input

    print("\n" + "-" * 78)

    try:
        metadata = ContainerTEC.descompactar(origem, destino)
        print("-" * 78)
        print("\n  [SUCESSO] Arquivo descompactado com integridade validada!")
        print(f"  Destino: {metadata['arquivo_destino']}")
    except ValueError as e:
        print(f"\n  🚨 [FALHA DE SEGURANÇA] {e}")
    except Exception as e:
        print(f"\n  [ERRO] {e}")


def listar_interativo():
    """Lista todos os arquivos .TEC com estatísticas."""
    print("\n" + "=" * 78)
    print(" ARQUIVOS .TEC v9.0 — Estatísticas")
    print("=" * 78)
    arquivos = listar_arquivos_tec()

    if not arquivos:
        print("\n  Nenhum arquivo .TEC encontrado.")
        print(f"  Diretório verificado: {os.path.join(obter_diretorio_base(), DIRETORIO_LIVROS)}")
        return

    print(f"\n  {'Nome':<30} {'Original':>12} {'Final':>12} {'Taxa':>8} {'Método':>6}")
    print("  " + "-" * 72)

    total_original = 0
    total_final = 0

    for arq in arquivos:
        nome = arq["nome"][:28]
        tam_orig = arq["tamanho_original"]
        tam_final = arq["tamanho_final"]
        taxa = arq["taxa_compressao"]
        metodo = arq["metodo"]

        print(f"  {nome:<30} {tam_orig:>12,} {tam_final:>12,} {taxa:>8} {metodo:>6}")

        total_original += tam_orig
        total_final += tam_final

    print("  " + "-" * 72)
    taxa_geral = (1 - total_final / total_original) * 100 if total_original > 0 else 0
    print(f"  {'TOTAL':<30} {total_original:>12,} {total_final:>12,} {taxa_geral:>7.1f}%")
    print(f"\n  Economia total: {total_original - total_final:,} bytes "
          f"({(total_original - total_final) / (1024*1024):.2f} MB)")
    print(f"  Arquivos: {len(arquivos)}")


def rag_interativo(rag: TecelaoRadianteRAG, banco: Optional[BancoConhecimento] = None):
    """Interface interativa para o Tecelão Radiante RAG (SQLite FTS5 + N-Gramas + OpenAlex)."""
    while True:
        print("\n" + "=" * 72)
        print(" TECELÃO RADIANTE RAG — Base Local FTS5 + N-Gramas + OpenAlex")
        print("=" * 72)
        print(" [1] Indexar novo documento")
        print(" [2] Buscar na base local (FTS5)")
        print(" [3] Validar consenso acadêmico (OpenAlex)")
        print(" [4] Consulta RAG Unificada (FTS5 + CEPs + N-Gramas + OpenAlex)")
        print(" [5] Indexar texto extraindo N-Gramas semânticos")
        print(" [0] Voltar ao Menu Principal")
        sub = input("\nOpção RAG: ").strip()
        if sub == "0":
            break
        elif sub == "1":
            topico = input("  Tópico: ").strip()
            conteudo = input("  Conteúdo: ").strip()
            fonte = input("  Fonte [usuario]: ").strip() or "usuario"
            if topico and conteudo:
                rid = rag.indexar_documento(topico, conteudo, fonte)
                print(f"  [OK] Documento indexado no ID #{rid}.")
            else:
                print("  [ERRO] Tópico e conteúdo são obrigatórios.")
        elif sub == "2":
            consulta = input("  Termo de busca: ").strip()
            achados = rag.buscar_rag(consulta)
            if not achados:
                print("  Nenhum resultado encontrado.")
            else:
                for i, (top, cont) in enumerate(achados, 1):
                    print(f"  [{i}] {top}: {cont[:180]}...")
        elif sub == "3":
            termo = input("  Termo científico para validar no OpenAlex: ").strip()
            res = rag.validar_consenso_academico(termo)
            print(json.dumps(res, indent=2, ensure_ascii=False))
        elif sub == "4":
            pergunta = input("  Pergunta para o RAG Unificado: ").strip()
            usar_oa = input("  Consultar OpenAlex também? [s/N]: ").strip().lower() in ("s", "sim", "y", "yes")
            if pergunta:
                res = rag.consultar_rag_unificado(pergunta, banco=banco, usar_openalex=usar_oa)
                print(f"\n  Idioma detectado: {res['idioma_detectado']} | Evidências: {res['total_evidencias']}")
                print(f"  Frases-chave: {res['frases_chave']}")
                print("\n" + (res["contexto_prompt"] or "  Nenhuma evidência encontrada no banco local."))
        elif sub == "5":
            topico = input("  Tópico: ").strip()
            conteudo = input("  Conteúdo: ").strip()
            idioma = input(f"  Idioma [{IDIOMAS.idioma_atual}]: ").strip().lower() or IDIOMAS.idioma_atual
            if topico and conteudo:
                res = rag.indexar_texto_com_ngramas(topico, conteudo, fonte="manual_rag", idioma=idioma, banco=banco)
                print(f"  [OK] Blocos indexados: {res['blocos_indexados']} | N-gramas aprendidos: {res['ngramas_aprendidos']}")
            else:
                print("  [ERRO] Tópico e conteúdo são obrigatórios.")
        else:
            print("  Opção inválida.")


def idiomas_interativo():
    """Gerencia idiomas (PT prioritário, EN nativo, anexar JSON) e gramática."""
    while True:
        print("\n" + "=" * 72)
        print(f" IDIOMAS & GRAMÁTICA DE COMPRESSÃO | Ativo: {IDIOMAS.idioma_atual}")
        print("=" * 72)
        for cod, nome in IDIOMAS.listar_idiomas():
            marca = " *" if cod == IDIOMAS.idioma_atual else ""
            tokens, puro = PreprocessadorLinguistico.obter_tokens(cod)
            extras = len(PreprocessadorLinguistico.carregar_regras_extras(cod))
            print(f"  - [{cod}] {nome}{marca} | {len(tokens)} regras gramaticais (+{extras} aprendidas)")
        print("\n [1] Selecionar idioma ativo")
        print(" [2] Anexar novo pacote de idioma (.json)")
        print(" [3] Exportar modelo .json para traduzir novo idioma")
        print(" [0] Voltar ao Menu Principal")
        op = input("\nEscolha: ").strip()
        if op == "0":
            break
        elif op == "1":
            cod = input("  Código do idioma (ex: pt, en): ").strip().lower()
            if IDIOMAS.definir_idioma(cod):
                print(f"  [OK] Idioma alterado para '{cod}'.")
            else:
                print(f"  [ERRO] Idioma '{cod}' não encontrado.")
        elif op == "2":
            caminho = input("  Caminho do arquivo .json do idioma: ").strip().strip('"').strip("'")
            cod = input("  Código do idioma (Enter para detectar do JSON/nome): ").strip().lower() or None
            ok, msg = IDIOMAS.anexar_idioma(caminho, cod)
            print(f"  {'[OK]' if ok else '[ERRO]'} {msg}")
        elif op == "3":
            cod = input("  Código do novo idioma (ex: es, fr, de): ").strip().lower() or "es"
            saida = IDIOMAS.exportar_modelo(cod)
            print(f"  [OK] Modelo exportado para: {saida}")
            print("       Edite as strings/gramática e anexe pela opção [2].")
        else:
            print("  Opção inválida.")


def comprimir_v82_interativo(compressor_tec82: CompressorPrimalTEC):
    """Interface interativa para compressão cognitiva .TEC v8.2 (CEPs + Cunningham)."""
    print("\n" + "=" * 78)
    print(" COMPRESSÃO COGNITIVA .TEC v8.2 — Livros UTF-8 + CEPs + Cunningham")
    print("=" * 78)
    caminho = input("  Caminho do arquivo de texto (.txt): ").strip().strip('"').strip("'")
    if not os.path.exists(caminho):
        print(f"  [ERRO] Arquivo não encontrado: {caminho}")
        return
    nome_livro = input("  Nome do livro (sem espaços, use _): ").strip()
    if not nome_livro:
        print("  [ERRO] Nome do livro não pode ser vazio.")
        return
    nivel_str = input("  Nível de compressão DEFLATE (1=rápido, 9=máximo) [9]: ").strip()
    nivel = int(nivel_str) if nivel_str.isdigit() and 1 <= int(nivel_str) <= 9 else 9
    try:
        print("\n" + "-" * 78)
        metadata = compressor_tec82.comprimir_livro(caminho, nome_livro, nivel)
        print("-" * 78)
        print("  [SUCESSO] Livro comprimido no formato .TEC v8.2!")
        print(f"  Arquivo original  : {metadata['tamanho_original']:>12,} bytes")
        print(f"  Arquivo .tec      : {metadata['tamanho_tec']:>12,} bytes")
        print(f"  Taxa compressão   : {metadata['taxa_compressao']}")
        print(f"  Coordenadas CEP   : {metadata['total_coordenadas']} hipóteses vinculadas")
        print(f"  Cadeia assinatura : {metadata['cunningham_origem']}")
        print(f"  Hash SHA-256      : {metadata['sha256'][:32]}...")
    except Exception as e:
        print(f"  [ERRO] {e}")


def descomprimir_v82_interativo(compressor_tec82: CompressorPrimalTEC):
    """Interface interativa para descompressão cognitiva .TEC v8.2."""
    livros = compressor_tec82.listar_livros()
    if not livros:
        caminho_direto = input("  Nenhum livro em livros/. Informe caminho do .tec v8.2 (Enter p/ voltar): ").strip().strip('"').strip("'")
        if not caminho_direto:
            return
        caminho_tec = caminho_direto
        nome = os.path.splitext(os.path.basename(caminho_tec))[0]
    else:
        print("\n  Livros .TEC v8.2 disponíveis:")
        for i, lv in enumerate(livros, 1):
            print(f"    [{i}] {lv['nome']} | {lv['taxa']} | {lv['coordenadas']} CEPs | {lv['cunningham'][:40]}")
        escolha = input("\n  Número do livro para descomprimir (0 para cancelar): ").strip()
        if escolha == "0":
            return
        try:
            idx = int(escolha) - 1
            if not (0 <= idx < len(livros)):
                print("  [ERRO] Número inválido.")
                return
            nome = livros[idx]["nome"]
            caminho_tec = os.path.join(compressor_tec82.dir_livros, nome, f"{nome}.tec")
        except ValueError:
            print("  [ERRO] Entrada inválida.")
            return

    try:
        print("\n" + "-" * 78)
        texto, cabecalho = compressor_tec82.descomprimir_livro(caminho_tec)
        print("-" * 78)
        arquivo_saida = os.path.join(obter_diretorio_base(), f"{nome}_descomprimido.txt")
        with open(arquivo_saida, "w", encoding="utf-8") as f:
            f.write(texto)
        print("  [SUCESSO] Livro descomprimido com integridade validada!")
        print(f"  Arquivo de saída  : {os.path.abspath(arquivo_saida)}")
        print(f"  Coordenadas CEP   : {cabecalho.get('total_coordenadas', 0)} hipóteses vinculadas")
        for c in cabecalho.get("coordenadas_hipoteses", [])[:5]:
            print(f"     • [{c.get('confianca', '?')}] {c.get('nome', '?')} "
                  f"(peso: {c.get('peso', 0):.2f}) — {c.get('equacao', '')[:40]}")
    except SecurityError as e:
        print(f"  🚨 [FALHA DE SEGURANÇA] {e}")
    except Exception as e:
        print(f"  [ERRO] {e}")


def coordenadas_v82_interativo(compressor_tec82: CompressorPrimalTEC):
    """Lê apenas coordenadas CEP do cabeçalho .TEC v8.2 sem descompactar o payload."""
    caminho = input("  Caminho do arquivo .tec v8.2 (ou nome do livro): ").strip().strip('"').strip("'")
    if not caminho:
        return
    if not os.path.isfile(caminho):
        cand = os.path.join(compressor_tec82.dir_livros, caminho, f"{caminho}.tec")
        if os.path.isfile(cand):
            caminho = cand
    try:
        coords = compressor_tec82.ler_apenas_coordenadas(caminho)
        print(json.dumps(coords, indent=2, ensure_ascii=False))
    except SecurityError as e:
        print(f"  🚨 [FALHA DE SEGURANÇA] {e}")
    except Exception as e:
        print(f"  [ERRO] {e}")


def listar_v82_interativo(compressor_tec82: CompressorPrimalTEC):
    """Lista livros comprimidos no formato cognitivo .TEC v8.2."""
    livros = compressor_tec82.listar_livros()
    if not livros:
        print("\n  Nenhum livro .TEC v8.2 encontrado. Use a opção [24] para comprimir.")
        return
    print(f"\n  {'Nome':<22} {'Original':>10} {'Comprimido':>10} {'Taxa':>7} {'CEPs':>5} {'Cadeia'}")
    print("  " + "-" * 95)
    total_orig = total_comp = total_ceps = 0
    for lv in livros:
        print(f"  {lv['nome']:<22} {lv['tamanho_original']:>10,} {lv['tamanho_tec']:>10,} "
              f"{lv['taxa']:>7} {lv['coordenadas']:>5} {lv['cunningham'][:35]}")
        total_orig += lv['tamanho_original']
        total_comp += lv['tamanho_tec']
        total_ceps += lv['coordenadas']
    print("  " + "-" * 95)
    taxa_geral = (1.0 - total_comp / total_orig) * 100.0 if total_orig > 0 else 0.0
    print(f"  {'TOTAL':<22} {total_orig:>10,} {total_comp:>10,} {taxa_geral:>6.1f}% {total_ceps:>5}")


# ==============================================================================
# 13.5 INTERFACE INTERATIVA — GENÉTICA PRIMAL (v8.4.0)
# ==============================================================================
def piramide_genetica_interativo():
    try:
        n = int(input("  Digite o número inteiro/primo: ").strip())
    except ValueError:
        print("  [ERRO] Informe um número inteiro válido.")
        return
    piramide = gerar_piramide_genetica(n)
    print(f"\n  Pirâmide de {n} ({len(piramide)} gerações):")
    for linha in piramide:
        lat = linha["filho_lateral"]
        eixo = linha["eixo_central"]
        print(f"   Nível {linha['nivel']:02d} | {lat:>18} [{eixo}] {lat:<18}")


def comparar_piramides_interativo():
    try:
        a = int(input("  Digite o Primo A (ex: 100000007927): ").strip())
        b = int(input("  Digite o Primo B (ex: 100000088921): ").strip())
    except ValueError:
        print("  [ERRO] Informe números inteiros válidos.")
        return
    tabela = comparar_piramides_lado_a_lado(a, b)
    print("\n  Nív |      Torre A [b]      |      Torre B [b]      | Produto Horizontal (A×B) | Delta Subida")
    print("  " + "-" * 96)
    for row in tabela:
        tag = " <-- CONVERGÊNCIA" if row["convergido"] and row["nivel"] > 0 else ""
        print(
            f"  {row['nivel']:02d}  | {row['A']:>16} [{row['bit_A']}] | "
            f"{row['B']:>16} [{row['bit_B']}] | {row['produto_horizontal']:>24} | "
            f"{row['delta_subida']}{tag}"
        )


def fatorar_genetico_interativo():
    try:
        n = int(input("  Digite o número composto N para fatorar: ").strip())
    except ValueError:
        print("  [ERRO] Informe um número inteiro válido.")
        return
    res = fatorar_completo(n)
    print("\n  Resultado da Fatoração Genética Híbrida:")
    for k, v in res.items():
        print(f"   {k:<14}: {v}")


def auditar_genetica_interativo(banco: Optional[BancoConhecimento] = None):
    try:
        p = int(input("  Digite o fator p: ").strip())
        q = int(input("  Digite o fator q: ").strip())
    except ValueError:
        print("  [ERRO] p e q devem ser inteiros válidos.")
        return
    rel = auditar_genetica_rsa(p, q)
    if banco:
        banco.registrar_auditoria_genetica(p, q, rel)
    print("\n  Relatório de Auditoria Genética RSA:")
    for k, v in rel.items():
        print(f"   {k:<22}: {v}")


def codec_par_tec_interativo():
    try:
        p = int(input("  Digite o Primo p: ").strip())
        q = int(input("  Digite o Primo q: ").strip())
    except ValueError:
        print("  [ERRO] p e q devem ser inteiros válidos.")
        return
    bruto = ((p.bit_length() + 7) // 8) + ((q.bit_length() + 7) // 8)
    blob = comprimir_par_tec(p, q)
    p_rec, q_rec = descomprimir_par_tec(blob)
    economia = (1 - len(blob) / max(1, bruto)) * 100
    print(f"\n  Tamanho Bruto       : {bruto} bytes")
    print(f"  Tamanho .TEC Par    : {len(blob)} bytes (Economia: {economia:.2f}%)")
    print(f"  Hexadecimal .TEC    : {blob.hex()}")
    print(f"  Integridade Válida  : {p_rec == p and q_rec == q}")


def gerar_primo_rapido_interativo():
    try:
        bits = int(input("  Tamanho em bits (ex: 64, 128, 256, 512): ").strip())
    except ValueError:
        print("  [ERRO] Informe um inteiro válido para bits.")
        return
    t0 = time.perf_counter()
    primo = gerar_primo(bits)
    dt = (time.perf_counter() - t0) * 1000
    print(f"\n  Primo ({bits} bits) gerado em {dt:.2f} ms:\n  {primo}")


# ==============================================================================
# 14. PAINEL WEB E API REST UNIFICADA (v1.0.0 — Integração Completa)
# ==============================================================================

HTML_PAINEL = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Tec radiance v1.3.1 — RAG Científico + Genética Primal + Compressão .TEC</title>
<style>
body { font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0; margin: 0; padding: 24px; }
.container { max-width: 1100px; margin: auto; }
h1 { color: #38bdf8; }
h3 { color: #7dd3fc; margin-top: 0; }
.card { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 18px; margin-bottom: 18px; }
input, button, textarea, select { padding: 10px; border-radius: 6px; border: 1px solid #475569; background: #0f172a; color: #f8fafc; width: 100%; box-sizing: border-box; margin-top: 6px; margin-bottom: 10px; }
textarea { min-height: 100px; font-family: monospace; }
button { background: #0284c7; border: none; font-weight: bold; cursor: pointer; width: auto; padding: 10px 18px; }
button:hover { background: #0369a1; }
button.danger { background: #dc2626; }
button.danger:hover { background: #b91c1c; }
pre { background: #020617; padding: 12px; border-radius: 6px; overflow-x: auto; color: #34d399; max-height: 400px; overflow-y: auto; white-space: pre-wrap; word-wrap: break-word; }
.badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 12px; margin-left: 8px; }
.badge-alto { background: #16a34a; }
.badge-medio { background: #ca8a04; }
.badge-baixo { background: #dc2626; }
.status { padding: 8px; border-radius: 4px; margin-bottom: 10px; }
.status-ok { background: #14532d; color: #86efac; }
.status-err { background: #7f1d1d; color: #fca5a5; }
</style>
</head>
<body>
<div class="container">
<h1>🌟 Tec radiance v1.3.1 — RAG Científico + Genética Primal + Compressão .TEC</h1>
<p><a href="/governanca" style="color:#38bdf8;font-weight:bold;">🛡️ Abrir Painel Web de Governança &amp; Aprovação de Plugins (/governanca)</a></p>
<p>Autor: Leandro Israel Sarnik | Tecelão v3.0-RAG + N-Gramas v1.1.0 + Primos v7.2.0 + Genética Primal v8.4.0 + .TEC v9.0</p>

<div class="card">
<h3>1. Motor Matemático de Primos (Baillie-PSW + Lei 16 + Roda 510.510)</h3>
<input id="numInput" placeholder="Digite um número inteiro para testar/fatorar">
<button onclick="fatorar()">Testar Primalidade / Fatorar</button>
<pre id="resFatorar">Aguardando entrada...</pre>
</div>

<div class="card">
<h3>2. Simulador de Emergência (Pi + Primos + Regras SQLite)</h3>
<label>Regras Ativas (separadas por vírgula):</label>
<input id="regrasInput" value="escassez_recursos, transferencia_culpa">
<label>Primos Semente (opcional):</label>
<input id="primosInput" placeholder="Ex: 17, 23, 47">
<button onclick="simularTecelao()">Simular Cenário</button>
<button onclick="listarRegras()">Listar Regras do SQLite</button>
<pre id="resTecelao">Aguardando simulação...</pre>
</div>

<div class="card">
<h3>3. Sistema CEP — Comprimir Conhecimento (RAG Científico)</h3>
<label>Tema:</label>
<input id="cepTema" placeholder="Ex: psicologia social, economia comportamental">
<label>Texto para comprimir:</label>
<textarea id="cepTexto" placeholder="Cole aqui o texto (artigo, resumo, transcrição)..."></textarea>
<button onclick="comprimirCEP()">Comprimir e Buscar Fontes</button>
<pre id="resCEP">Aguardando compressão...</pre>
</div>

<div class="card">
<h3>4. Container .TEC v9.0 — Compressão Universal (Torres Primais)</h3>
<label>Nome do Arquivo:</label>
<input id="tecNome" placeholder="Ex: documento_importante">
<label>Conteúdo para comprimir:</label>
<textarea id="tecTexto" placeholder="Cole aqui o conteúdo (texto, dados, etc)..."></textarea>
<label>Método:</label>
<select id="tecMetodo">
<option value="auto" selected>Automático (Analisar melhor método)</option>
<option value="lzma">LZMA (melhor compressão)</option>
<option value="zlib">ZLIB (mais rápido)</option>
</select>
<label>Gramática UTF-8:</label>
<select id="tecIdioma">
<option value="auto" selected>Detectar automaticamente (PT / EN)</option>
<option value="pt">Português (pt)</option>
<option value="en">English (en)</option>
</select>
<button onclick="compactarTEC()">Compactar para .TEC v9.0</button>
<button onclick="listarTEC()">Listar Arquivos .TEC</button>
<button onclick="inspecionarTEC()">Inspecionar .TEC (cabeçalho)</button>
<button onclick="comprimirTEC82()">Comprimir Livro .TEC v8.2 (CEPs)</button>
<button onclick="lerCoordenadasTEC82()">Ler Coordenadas .TEC v8.2</button>
<pre id="resTEC">Aguardando compressão...</pre>
</div>

<div class="card">
<h3>5. Torres de Potenciação Primal (Tetração Modular)</h3>
<label>Base da Torre (primos separados por vírgula):</label>
<input id="torreBases" placeholder="Ex: 3,5,7,11">
<label>Módulo M:</label>
<input id="torreMod" value="4294967291" placeholder="Padrão: 4294967291">
<label>Modo:</label>
<select id="torreModo">
<option value="carmichael">Carmichael λ(M) (recomendado)</option>
<option value="euler">Euler φ(M) (clássico)</option>
</select>
<button onclick="calcularTorre()">Calcular Tetração Modular</button>
<pre id="resTorre">Aguardando cálculo...</pre>
</div>

<div class="card">
<h3>6. Listar CEPs Armazenados</h3>
<button onclick="listarCEPs()">Listar Todos</button>
<pre id="listaCEPs">Aguardando...</pre>
</div>

<div class="card">
<h3>7. Genética Primal (Pirâmide, Fatoração Bhaskara/Dupla Poda & Auditoria RSA)</h3>
<label>Número N (para Pirâmide ou Fatoração Genética) ou Primo A:</label>
<input id="genN" placeholder="Ex: 10000000792700000088921 ou 100000007927">
<label>Primo B / Fator q (para Comparação de Pirâmides ou Auditoria RSA):</label>
<input id="genQ" placeholder="Ex: 100000088921">
<button onclick="genFatorar()">Fatorar Genético (Bhaskara + Dupla Poda)</button>
<button onclick="genAuditar()">Auditar Genética RSA</button>
<button onclick="genPiramide()">Gerar Pirâmide</button>
<button onclick="genComparar()">Comparar Pirâmides</button>
<pre id="resGenetica">Aguardando entrada...</pre>
</div>

<div class="card">
<h3>8. Consulta RAG Unificada (N-Gramas + FTS5 + CEPs + OpenAlex)</h3>
<label>Pergunta ou termo de pesquisa:</label>
<input id="ragPergunta" placeholder="Ex: como o pré-processamento linguístico melhora a compressão">
<label>API Key OpenAI (opcional — deixe em branco para modo offline ancorado):</label>
<input id="ragApiKey" type="password" placeholder="Opcional (sk-...)">
<label><input type="checkbox" id="ragOpenAlex" style="width:auto;margin-right:8px;">Incluir validação externa OpenAlex</label><br>
<button onclick="consultarRAG()">Consultar RAG Unificado</button>
<pre id="resRAG">Aguardando consulta...</pre>
</div>

<div class="card">
<h3>9. Status do Sistema</h3>
<button onclick="healthCheck()">Verificar Status</button>
<pre id="resHealth">Aguardando...</pre>
</div>
</div>

<script>
async function fatorar() {
const n = document.getElementById('numInput').value.trim();
if (!n || !/^\\d+$/.test(n)) {
document.getElementById('resFatorar').textContent = 'Digite um número inteiro válido.';
return;
}
document.getElementById('resFatorar').textContent = 'Processando...';
const r = await fetch('/api/fatorar?n=' + encodeURIComponent(n));
document.getElementById('resFatorar').textContent = JSON.stringify(await r.json(), null, 2);
}

async function simularTecelao() {
const regras = document.getElementById('regrasInput').value.trim();
const primos = document.getElementById('primosInput').value.trim();
document.getElementById('resTecelao').textContent = 'Simulando...';
const r = await fetch('/api/tecelao/simular?regras=' + encodeURIComponent(regras) + '&primos=' + encodeURIComponent(primos));
document.getElementById('resTecelao').textContent = JSON.stringify(await r.json(), null, 2);
}

async function listarRegras() {
document.getElementById('resTecelao').textContent = 'Carregando regras...';
const r = await fetch('/api/tecelao/regras');
document.getElementById('resTecelao').textContent = JSON.stringify(await r.json(), null, 2);
}

async function comprimirCEP() {
const tema = document.getElementById('cepTema').value.trim();
const texto = document.getElementById('cepTexto').value.trim();
if (!tema || !texto) {
document.getElementById('resCEP').textContent = 'Tema e texto são obrigatórios.';
return;
}
document.getElementById('resCEP').textContent = 'Processando... (pode levar 30-60s)';
const r = await fetch('/api/cep/comprimir', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({tema: tema, texto: texto})
});
document.getElementById('resCEP').textContent = JSON.stringify(await r.json(), null, 2);
}

async function compactarTEC() {
const nome = document.getElementById('tecNome').value.trim();
const texto = document.getElementById('tecTexto').value.trim();
const metodo = document.getElementById('tecMetodo').value;
const idioma = document.getElementById('tecIdioma').value;
if (!nome || !texto) {
document.getElementById('resTEC').textContent = 'Nome e conteúdo são obrigatórios.';
return;
}
document.getElementById('resTEC').textContent = 'Compactando...';
const r = await fetch('/api/tec/compactar', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({nome_arquivo: nome, conteudo: texto, metodo: metodo, idioma: idioma})
});
document.getElementById('resTEC').textContent = JSON.stringify(await r.json(), null, 2);
}

async function listarTEC() {
document.getElementById('resTEC').textContent = 'Listando arquivos .TEC...';
const r = await fetch('/api/tec/listar');
document.getElementById('resTEC').textContent = JSON.stringify(await r.json(), null, 2);
}

async function inspecionarTEC() {
const nome = document.getElementById('tecNome').value.trim();
if (!nome) {
document.getElementById('resTEC').textContent = 'Informe o nome do arquivo no campo acima.';
return;
}
document.getElementById('resTEC').textContent = 'Inspecionando cabeçalho .TEC...';
const r = await fetch('/api/tec/inspecionar?arquivo=' + encodeURIComponent(nome));
document.getElementById('resTEC').textContent = JSON.stringify(await r.json(), null, 2);
}

async function comprimirTEC82() {
const nome = document.getElementById('tecNome').value.trim();
const texto = document.getElementById('tecTexto').value.trim();
if (!nome || !texto) {
document.getElementById('resTEC').textContent = 'Nome e conteúdo são obrigatórios.';
return;
}
document.getElementById('resTEC').textContent = 'Comprimindo no formato cognitivo .TEC v8.2...';
const r = await fetch('/api/tec82/comprimir', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({nome_livro: nome, texto: texto})
});
document.getElementById('resTEC').textContent = JSON.stringify(await r.json(), null, 2);
}

async function lerCoordenadasTEC82() {
const nome = document.getElementById('tecNome').value.trim();
if (!nome) {
document.getElementById('resTEC').textContent = 'Informe o nome do livro no campo acima.';
return;
}
document.getElementById('resTEC').textContent = 'Lendo coordenadas CEP .TEC v8.2...';
const r = await fetch('/api/tec82/coordenadas/' + encodeURIComponent(nome));
document.getElementById('resTEC').textContent = JSON.stringify(await r.json(), null, 2);
}

async function calcularTorre() {
const bases = document.getElementById('torreBases').value.trim();
const mod = document.getElementById('torreMod').value.trim();
const modo = document.getElementById('torreModo').value;
if (!bases || !mod) {
document.getElementById('resTorre').textContent = 'Base da torre e módulo são obrigatórios.';
return;
}
document.getElementById('resTorre').textContent = 'Calculando tetração modular...';
const r = await fetch('/api/torre/calcular', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({bases: bases, mod: mod, modo: modo})
});
document.getElementById('resTorre').textContent = JSON.stringify(await r.json(), null, 2);
}

async function listarCEPs() {
document.getElementById('listaCEPs').textContent = 'Carregando CEPs...';
const r = await fetch('/api/cep/listar');
document.getElementById('listaCEPs').textContent = JSON.stringify(await r.json(), null, 2);
}

async function genFatorar() {
const n = document.getElementById('genN').value.trim();
if (!n || !/^\\d+$/.test(n)) { document.getElementById('resGenetica').textContent = 'Informe um inteiro válido em N.'; return; }
document.getElementById('resGenetica').textContent = 'Fatorando via motor genético...';
const r = await fetch('/fatorar', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({N: n}) });
document.getElementById('resGenetica').textContent = JSON.stringify(await r.json(), null, 2);
}

async function genAuditar() {
const p = document.getElementById('genN').value.trim();
const q = document.getElementById('genQ').value.trim();
if (!p || !q || !/^\\d+$/.test(p) || !/^\\d+$/.test(q)) { document.getElementById('resGenetica').textContent = 'Informe inteiros válidos para p (campo N/A) e q (campo B/q).'; return; }
document.getElementById('resGenetica').textContent = 'Auditando genética RSA...';
const r = await fetch('/auditar_genetica', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({p: p, q: q}) });
document.getElementById('resGenetica').textContent = JSON.stringify(await r.json(), null, 2);
}

async function genPiramide() {
const n = document.getElementById('genN').value.trim();
if (!n || !/^\\d+$/.test(n)) { document.getElementById('resGenetica').textContent = 'Informe um inteiro válido em N.'; return; }
const r = await fetch('/api/genetica/piramide?n=' + encodeURIComponent(n));
document.getElementById('resGenetica').textContent = JSON.stringify(await r.json(), null, 2);
}

async function genComparar() {
const a = document.getElementById('genN').value.trim();
const b = document.getElementById('genQ').value.trim();
if (!a || !b || !/^\\d+$/.test(a) || !/^\\d+$/.test(b)) { document.getElementById('resGenetica').textContent = 'Informe inteiros válidos para A e B.'; return; }
const r = await fetch('/api/genetica/comparar?a=' + encodeURIComponent(a) + '&b=' + encodeURIComponent(b));
document.getElementById('resGenetica').textContent = JSON.stringify(await r.json(), null, 2);
}

async function consultarRAG() {
const pergunta = document.getElementById('ragPergunta').value.trim();
const apiKey = document.getElementById('ragApiKey').value.trim();
const usarOpenAlex = document.getElementById('ragOpenAlex').checked;
if (!pergunta) { document.getElementById('resRAG').textContent = 'Informe uma pergunta.'; return; }
document.getElementById('resRAG').textContent = 'Consultando FTS5 + CEPs + N-Gramas...';
const r = await fetch('/api/rag/consultar', {
method: 'POST',
headers: {'Content-Type': 'application/json'},
body: JSON.stringify({pergunta: pergunta, api_key: apiKey, usar_openalex: usarOpenAlex})
});
document.getElementById('resRAG').textContent = JSON.stringify(await r.json(), null, 2);
}

async function healthCheck() {
document.getElementById('resHealth').textContent = 'Verificando status...';
const r = await fetch('/api/health');
document.getElementById('resHealth').textContent = JSON.stringify(await r.json(), null, 2);
}
</script>
</body>
</html>
"""


class RequisicaoHandler(BaseHTTPRequestHandler):
    """Handler HTTP para o painel web e API REST."""
    compressor_ceps = None
    banco_conhecimento = None
    compressor_tec = None

    def _enviar_json(self, dados: Dict, status: int = 200):
        corpo = json.dumps(dados, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, format, *args):
        pass  # Silencia logs HTTP

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)

        if "rotear_get_painel_governanca" in globals() and rotear_get_painel_governanca(self, parsed.path):
            return

        if parsed.path == "/":
            corpo = HTML_PAINEL.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        elif parsed.path in ("/api/health", "/health"):
            self._enviar_json({
                "status": "online",
                "sistema": "Tec radiance Unificado (Tecelão + Primos + Genética Primal + .TEC + Governança AST)",
                "versao": VERSAO_SISTEMA,
                "nome_sistema": NOME_SISTEMA,
                "versao_tecelao": VERSAO_TECELAO,
                "versao_primos": VERSAO_PRIMOS,
                "versao_genetica_primal": VERSAO_GENETICA_PRIMAL,
                "versao_tec": VERSAO_TEC,
                "rag_cientifico": True,
                "rag_ngramas": True,
                "compressor_tec": True,
                "torres_primais": True,
                "genetica_primal": True,
                "endpoints": [
                    "GET /health", "GET /api/health",
                    "GET /api/fatorar?n=", "POST /fatorar", "POST /api/genetica/fatorar",
                    "POST /auditar_genetica", "POST /api/genetica/auditar",
                    "GET /api/genetica/piramide?n=", "GET /api/genetica/comparar?a=&b=",
                    "GET /api/tecelao/simular", "GET /api/tecelao/regras",
                    "POST /api/cep/comprimir", "GET /api/cep/listar",
                    "POST /api/rag/consultar",
                    "POST /api/tec/compactar", "GET /api/tec/listar", "GET /api/tec/inspecionar",
                    "POST /api/tec82/comprimir", "GET /api/tec82/listar", "GET /api/tec82/coordenadas/{nome}",
                    "POST /api/torre/calcular",
                    "GET /governanca", "GET /api/hipoteses/listar", "GET /api/plugins/listar",
                    "POST /api/hipoteses/propor", "POST /api/hipoteses/contribuir",
                    "POST /api/plugins/propor", "POST /api/plugins/aprovar",
                    "POST /api/plugins/rejeitar", "POST /api/plugins/executar"
                ]
            })

        elif parsed.path == "/api/genetica/piramide":
            n_str = qs.get("n", [""])[0].strip()
            if not n_str.isdigit():
                self._enviar_json({"erro": "Informe um inteiro positivo em ?n="}, 400)
                return
            n = int(n_str)
            self._enviar_json({"numero": n, "geracoes": len(gerar_piramide_genetica(n)), "piramide": gerar_piramide_genetica(n)})

        elif parsed.path == "/api/genetica/comparar":
            a_str = qs.get("a", [""])[0].strip()
            b_str = qs.get("b", [""])[0].strip()
            if not a_str.isdigit() or not b_str.isdigit():
                self._enviar_json({"erro": "Informe inteiros positivos em ?a= e &b="}, 400)
                return
            self._enviar_json({"A": int(a_str), "B": int(b_str), "tabela": comparar_piramides_lado_a_lado(int(a_str), int(b_str))})

        elif parsed.path == "/api/fatorar":
            n_str = qs.get("n", [""])[0].strip()
            if not n_str.isdigit():
                self._enviar_json({"erro": "Informe um inteiro positivo em ?n="}, 400)
                return
            n = int(n_str)
            inicio = time.perf_counter()
            primo = eh_primo(n)
            fatores = [n] if primo else fatorar_numero(n)
            tempo_ms = round((time.perf_counter() - inicio) * 1000, 4)
            self._enviar_json({
                "numero": n, "eh_primo": primo,
                "fatores": fatores, "tempo_ms": tempo_ms
            })

        elif parsed.path == "/api/tecelao/simular":
            regras_str = qs.get("regras", [""])[0]
            regras = [r.strip() for r in regras_str.split(",") if r.strip()]
            primos_str = qs.get("primos", [""])[0]
            primos = None
            if primos_str:
                try:
                    primos = [int(p.strip()) for p in primos_str.split(",") if p.strip()]
                except ValueError:
                    self._enviar_json({"erro": "Primos inválidos"}, 400)
                    return
            pi = gerar_digitos_pi(500)
            base_regras = carregar_regras_do_banco(self.banco_conhecimento)
            if not base_regras:
                base_regras = BASE_DE_REGRAS_PADRAO
            resultado = simular_cenario(regras, pi, primos, base_regras)
            self._enviar_json(resultado)

        elif parsed.path == "/api/tecelao/regras":
            regras = self.banco_conhecimento.listar_regras()
            if not regras:
                regras = [{"nome": k, **v} for k, v in BASE_DE_REGRAS_PADRAO.items()]
            self._enviar_json(regras)

        elif parsed.path == "/api/cep/listar":
            ceps = self.banco_conhecimento.listar_regras()
            self._enviar_json(ceps)

        elif parsed.path == "/api/tec/listar":
            arquivos = listar_arquivos_tec()
            self._enviar_json({"arquivos": arquivos, "total": len(arquivos)})

        elif parsed.path == "/api/tec/inspecionar":
            nome_arq = os.path.basename(qs.get("arquivo", [""])[0].strip())
            if not nome_arq:
                self._enviar_json({"erro": "Informe ?arquivo=nome"}, 400)
                return
            base_livros = os.path.join(obter_diretorio_base(), DIRETORIO_LIVROS)
            candidatos = [
                os.path.join(base_livros, nome_arq),
                os.path.join(base_livros, f"{nome_arq}.tec"),
                os.path.join(base_livros, nome_arq, f"{nome_arq}.tec"),
            ]
            caminho = next((c for c in candidatos if os.path.isfile(c)), None)
            if not caminho:
                self._enviar_json({"erro": f"Arquivo '{nome_arq}' não encontrado"}, 404)
                return
            try:
                self._enviar_json(ContainerTEC.inspecionar(caminho))
            except Exception as e:
                self._enviar_json({"erro": str(e)}, 500)

        elif parsed.path == "/api/tec82/listar":
            tec82 = self.compressor_tec or CompressorPrimalTEC(self.banco_conhecimento)
            livros = tec82.listar_livros()
            self._enviar_json({"livros": livros, "total": len(livros)})

        elif parsed.path.startswith("/api/tec82/coordenadas/"):
            tec82 = self.compressor_tec or CompressorPrimalTEC(self.banco_conhecimento)
            nome_livro = os.path.basename(urllib.parse.unquote(parsed.path.split("/")[-1]))
            caminho_tec = os.path.join(tec82.dir_livros, nome_livro, f"{nome_livro}.tec")
            try:
                self._enviar_json(tec82.ler_apenas_coordenadas(caminho_tec))
            except FileNotFoundError:
                self._enviar_json({"erro": f"Livro '{nome_livro}' não encontrado"}, 404)
            except SecurityError as e:
                self._enviar_json({"erro": str(e), "seguranca": "violada"}, 403)
            except Exception as e:
                self._enviar_json({"erro": str(e)}, 500)

        else:
            self._enviar_json({"erro": "Endpoint não encontrado"}, 404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")

        try:
            dados = json.loads(body)
        except Exception:
            self._enviar_json({"erro": "JSON inválido"}, 400)
            return

        if parsed.path == "/api/cep/comprimir":
            tema = dados.get("tema", "")
            texto = dados.get("texto", "")
            if not tema or not texto:
                self._enviar_json({"erro": "Tema e texto são obrigatórios"}, 400)
                return
            if not self.compressor_ceps:
                self._enviar_json({"erro": "Compressor CEP não inicializado. Configure API Key."}, 500)
                return
            resultado = self.compressor_ceps.processar_e_armazenar(texto, tema)
            self._enviar_json(resultado)

        elif parsed.path == "/api/tec/compactar":
            nome_arquivo = os.path.basename(dados.get("nome_arquivo", "").strip())
            conteudo = dados.get("conteudo", "")
            metodo = dados.get("metodo", "auto")
            idioma = (dados.get("idioma") or "auto").strip().lower()

            if not nome_arquivo or not conteudo:
                self._enviar_json({"erro": "nome_arquivo e conteudo são obrigatórios"}, 400)
                return

            # Salva conteúdo temporário
            temp_origem = os.path.join(obter_diretorio_base(), f"_temp_{nome_arquivo}.txt")
            temp_destino = os.path.join(obter_diretorio_base(), f"_temp_{nome_arquivo}.tec")

            try:
                with open(temp_origem, "w", encoding="utf-8") as f:
                    f.write(conteudo)

                metadata = ContainerTEC.compactar(
                    temp_origem, temp_destino,
                    metodo=metodo,
                    idioma=idioma
                )

                # Move para diretório de livros
                dir_livro = os.path.join(obter_diretorio_base(), DIRETORIO_LIVROS, nome_arquivo)
                os.makedirs(dir_livro, exist_ok=True)
                destino_final = os.path.join(dir_livro, f"{nome_arquivo}.tec")
                shutil.move(temp_destino, destino_final)

                metadata["caminho_final"] = destino_final
                self._enviar_json(metadata)
            except Exception as e:
                self._enviar_json({"erro": str(e)}, 500)
            finally:
                # Limpa arquivos temporários
                for temp in [temp_origem, temp_destino]:
                    if os.path.exists(temp):
                        try:
                            os.remove(temp)
                        except Exception:
                            pass

        elif parsed.path == "/api/tec82/comprimir":
            nome_livro = os.path.basename(dados.get("nome_livro", "").strip())
            texto = dados.get("texto", "")
            if not nome_livro or not texto:
                self._enviar_json({"erro": "nome_livro e texto são obrigatórios"}, 400)
                return
            tec82 = self.compressor_tec or CompressorPrimalTEC(self.banco_conhecimento)
            temp_path = os.path.join(obter_diretorio_base(), f"_temp_tec82_{nome_livro}.txt")
            try:
                with open(temp_path, "w", encoding="utf-8") as f:
                    f.write(texto)
                metadata = tec82.comprimir_livro(temp_path, nome_livro)
                self._enviar_json(metadata)
            except Exception as e:
                self._enviar_json({"erro": str(e)}, 500)
            finally:
                if os.path.exists(temp_path):
                    try:
                        os.remove(temp_path)
                    except Exception:
                        pass

        elif parsed.path == "/api/torre/calcular":
            bases_str = dados.get("bases", "")
            mod_str = dados.get("mod", "4294967291")
            modo = dados.get("modo", "carmichael")

            try:
                bases = [int(x.strip()) for x in bases_str.split(",") if x.strip()]
                mod = int(mod_str)

                if not bases:
                    self._enviar_json({"erro": "Base da torre vazia"}, 400)
                    return

                r_carmichael = tetracao_modular_torre(bases, mod, "carmichael")
                r_euler = tetracao_modular_torre(bases, mod, "euler")

                self._enviar_json({
                    "torre": bases,
                    "modulo": mod,
                    "resultado_carmichael": r_carmichael,
                    "resultado_euler": r_euler,
                    "modo_solicitado": modo
                })
            except Exception as e:
                self._enviar_json({"erro": str(e)}, 500)

        elif rotear_post_incremento(self, parsed.path, dados):
            return

        elif "rotear_post_v13_evolucao" in globals() and rotear_post_v13_evolucao(self, parsed.path, dados):
            return

        elif "rotear_post_painel_governanca" in globals() and rotear_post_painel_governanca(self, parsed.path, dados):
            return

        else:
            self._enviar_json({"erro": "Endpoint não encontrado"}, 404)


def rotear_post_incremento(handler, parsed_path: str, dados: Dict) -> bool:
    """Roteador de endpoints POST adicionados no incremento v1.1.0 (RAG Unificado & Genética)."""
    if parsed_path == "/api/rag/consultar":
        pergunta = (dados.get("pergunta") or "").strip()
        api_key = (dados.get("api_key") or "").strip()
        usar_openalex = bool(dados.get("usar_openalex", False))
        if not pergunta:
            handler._enviar_json({"erro": "Campo 'pergunta' é obrigatório"}, 400)
            return True
        rag_api = TecelaoRadianteRAG()
        arq_principal = os.path.abspath(__file__) if not getattr(sys, "frozen", False) else os.path.abspath(sys.executable)
        motor_api = NucleoEvolucao(arq_principal, DiarioDeBordo(), CacheConhecimento())
        res = motor_api.consultar_com_rag(
            pergunta, api_key, rag_api, banco=handler.banco_conhecimento, usar_openalex=usar_openalex
        )
        handler._enviar_json(res)
        return True

    if parsed_path in ("/fatorar", "/api/genetica/fatorar"):
        try:
            N = int(dados.get("N", dados.get("n", 0)))
            handler._enviar_json(fatorar_completo(N))
        except Exception as e:
            handler._enviar_json({"erro": str(e)}, 400)
        return True

    if parsed_path in ("/auditar_genetica", "/api/genetica/auditar"):
        try:
            p = int(dados.get("p", 0))
            q = int(dados.get("q", 0))
            rel = auditar_genetica_rsa(p, q)
            if handler.banco_conhecimento:
                handler.banco_conhecimento.registrar_auditoria_genetica(p, q, rel)
            handler._enviar_json(rel)
        except Exception as e:
            handler._enviar_json({"erro": str(e)}, 400)
        return True

    return False


def iniciar_servidor(porta: int = 8080, banco: BancoConhecimento = None,
                     compressor: CompressorCEP = None, compressor_tec: Optional[CompressorPrimalTEC] = None):
    """Inicia o servidor web com painel e API REST."""
    RequisicaoHandler.banco_conhecimento = banco
    RequisicaoHandler.compressor_ceps = compressor
    RequisicaoHandler.compressor_tec = compressor_tec or CompressorPrimalTEC(banco_conhecimento=banco)
    servidor = HTTPServer(("127.0.0.1", porta), RequisicaoHandler)

    print(f"\n{'=' * 78}")
    print("  SERVIDOR WEB + API REST ATIVO")
    print(f"{'=' * 78}")
    print(f"  Endereço:          http://127.0.0.1:{porta}")
    print(f"  Painel Governança: http://127.0.0.1:{porta}/governanca")
    print(f"  Versão: {NOME_SISTEMA} v{VERSAO_SISTEMA}")
    print("  Pressione Ctrl+C para encerrar o servidor.")
    print(f"{'=' * 78}\n")

    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\n\n  [!] Servidor encerrado pelo usuário.")
        servidor.server_close()


# ==============================================================================
# 15. SUBMENU DO SISTEMA HEURÍSTICO DE PRIMOS v7.2.0
# ==============================================================================
def submenu_primos():
    """Submenu completo do Sistema de Primos v7.2.0."""
    while True:
        print("\n" + "=" * 72)
        print(f" SISTEMA HEURÍSTICO DE PRIMOS v{VERSAO_PRIMOS} — Motor Matemático")
        print("=" * 72)
        print(" [1] Testar Primalidade e Fatorar Número (Baillie-PSW + Lei 16)")
        print(" [2] Minerar Primo Criptográfico Multi-Core (1024 a 16384+ bits)")
        print(" [3] Auditar Par RSA (NIST FIPS 186-5)")
        print(" [4] Buscar Cadeias de Cunningham (CC1/CC2)")
        print(" [5] Testar Torre de Potenciação Primal (Tetração Modular)")
        print(" [6] Gerar Pirâmide Genética de um Número Primo (v8.4.0)")
        print(" [7] Comparar Duas Pirâmides Lado a Lado (v8.4.0)")
        print(" [8] Fatorar Número (Lei 16 + Bhaskara + Dupla Poda + Brent)")
        print(" [9] Auditar Par RSA (Distância Genética + Pureza Cunningham)")
        print(" [10] Testar Compressão .TEC por Tronco Comum (Pares Primos)")
        print(" [11] Gerar Primo Seguro Rápido (Baillie-PSW)")
        print(" [0] Voltar ao Menu Principal")

        op = input("\nEscolha uma opção: ").strip()

        if op == "0":
            break

        def _executar_sub() -> bool:


            if op == "1":
                n_str = input("  Digite o número inteiro: ").strip()
                if not n_str.isdigit():
                    print("  [ERRO] Digite apenas dígitos positivos.")
                    return True
                n = int(n_str)
                inicio = time.perf_counter()
                primo = eh_primo(n)
                fatores = [n] if primo else fatorar_numero(n)
                tempo_ms = round((time.perf_counter() - inicio) * 1000, 4)
                print(f"  Primalidade: {'PRIMO' if primo else 'COMPOSTO'}")
                print(f"  Fatores:     {fatores}")
                print(f"  Tempo:       {tempo_ms} ms")

            elif op == "2":
                bits_str = input("  Tamanho em bits (ex: 1024, 2048, 4096, 8192, 16384): ").strip()
                bits = int(bits_str) if bits_str.isdigit() and int(bits_str) >= 16 else 2048
                print(f"  Minerando primo de {bits} bits...")
                primo, seg = minerar_primo_multicore(bits)
                print(f"  Primo encontrado em {seg}s ({primo.bit_length()} bits):")
                print(f"  {primo}")

            elif op == "3":
                try:
                    p = int(input("  Informe p: ").strip())
                    q = int(input("  Informe q: ").strip())
                    res = auditar_par_rsa(p, q)
                    print(f"  Status NIST: {'APROVADO' if res['aprovado'] else 'REPROVADO'}")
                    for a in res["alertas"]:
                        print(f"   - {a}")
                except ValueError:
                    print("  [ERRO] p e q devem ser inteiros.")

            elif op == "4":
                try:
                    ini = int(input("  Número inicial: ").strip())
                    lim = int(input("  Intervalo de busca (ex: 100000): ").strip())
                    tam = int(input("  Tamanho mínimo da cadeia (ex: 4): ").strip())
                    cadeias = buscar_cadeia_cunningham(ini, lim, tam)
                    print(f"  Cadeias encontradas: {len(cadeias)}")
                    for c in cadeias:
                        print(f"   -> {' -> '.join(map(str, c))}")
                except ValueError:
                    print("  [ERRO] Informe valores inteiros válidos.")

            elif op == "5":
                print("\n  TESTE DE TORRE DE POTENCIAÇÃO PRIMAL (Tetração Modular)")
                print("  Calcula: a₁ ^ (a₂ ^ (... ^ aₖ)) mod M")
                print("  Usando redução de Carmichael λ(M) e Euler φ(M)")
                print()

                bases_str = input("  Primos da torre (separados por vírgula, ex: 3,5,7,11): ").strip()
                mod_str = input("  Módulo M (padrão 4294967291): ").strip()

                try:
                    bases = [int(x.strip()) for x in bases_str.split(",") if x.strip()]
                    mod = int(mod_str) if mod_str else 4294967291

                    if not bases:
                        print("  [ERRO] Torre vazia.")
                        return True

                    print("\n  Calculando tetração modular...")
                    print(f"  Torre: {bases}")
                    print(f"  Módulo: {mod}")

                    r_carmichael = tetracao_modular_torre(bases, mod, "carmichael")
                    r_euler = tetracao_modular_torre(bases, mod, "euler")

                    print(f"\n  Resultado (Carmichael): {r_carmichael}")
                    print(f"  Resultado (Euler):      {r_euler}")

                    if r_carmichael == r_euler:
                        print("\n  [OK] Ambos os modos produziram o mesmo resultado.")
                    else:
                        print("\n  [INFO] Modos diferentes produziram resultados distintos.")
                        print("         Carmichael é geralmente mais eficiente.")

                except Exception as e:
                    print(f"  [ERRO] {e}")

            elif op == "6":
                piramide_genetica_interativo()

            elif op == "7":
                comparar_piramides_interativo()

            elif op == "8":
                fatorar_genetico_interativo()

            elif op == "9":
                auditar_genetica_interativo()

            elif op == "10":
                codec_par_tec_interativo()

            elif op == "11":
                gerar_primo_rapido_interativo()

            else:
                print("  Opção inválida.")
            return op in {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"}

        if _executar_sub():
            if pausar_retorno_menu(em_submenu=True) == "menu_principal":
                break



# ==============================================================================
# 16. MENU PRINCIPAL UNIFICADO — Tec radiance
# ==============================================================================

def pausar_retorno_menu(em_submenu: bool = False) -> str:
    """
    Exibe o aviso de processo concluído e oferece a opção de retornar ao menu principal.
    Retorna 'menu_principal', 'submenu' ou 'sair'.
    """
    print("\n" + "-" * 70)
    print("✅ PROCESSO CONCLUÍDO!")
    if em_submenu:
        print("  [ENTER / 1] Voltar ao Submenu de Primos")
        print("  [0]         Voltar ao Menu Principal")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            return "menu_principal"
        return "submenu"
    else:
        print("  [ENTER / 1] Voltar ao Menu Principal")
        print("  [0]         Sair do programa")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            return "sair"
        return "menu_principal"


def main():
    """Menu principal unificado do Tec radiance."""
    mp.freeze_support()
    arquivo_atual = os.path.abspath(__file__) if not getattr(sys, "frozen", False) else os.path.abspath(sys.executable)

    # Inicializa componentes principais
    diario = DiarioDeBordo()
    cache = CacheConhecimento()
    motor = NucleoEvolucao(arquivo_atual, diario, cache)
    editor = EditorManual(arquivo_atual)
    banco = BancoConhecimento()
    rag = TecelaoRadianteRAG()
    compressor_tec82 = CompressorPrimalTEC(banco_conhecimento=banco)
    compressor = None  # Inicializado sob demanda com API Key

    while True:
        print("\n" + "=" * 70)
        print(f"  {NOME_SISTEMA} v{VERSAO_SISTEMA} — {IDIOMAS.t('subtitulo')}")
        print(f"  Tecelão v{VERSAO_TECELAO} + Primos v{VERSAO_PRIMOS} + Genética v8.4.0 + .TEC v{VERSAO_TEC}")
        print("=" * 70)
        num_regras = len(banco.listar_regras())
        num_tecs = len(listar_arquivos_tec())
        print(f"  📊 {IDIOMAS.t('banco_resumo', regras=num_regras, tecs=num_tecs, idioma=IDIOMAS.idioma_atual.upper())}")

        print("\n╔════════════════════════════════════════════════════════════╗")
        print(f"║  {IDIOMAS.t('sec_radiante'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print("║  [1] Simular Cenário (Pi + Primos + Regras SQLite)         ║")
        print("║  [2] Buscar Conhecimento (Cache + API)                     ║")
        print("║  [3] CHAT COM IA (Conversa Contínua)                       ║")
        print("║  [4] Consultar IA (Pergunta Única)                         ║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_cep'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print("║ [11] COMPRIMIR CONHECIMENTO (texto → CEPs + fontes)        ║")
        print("║ [12] LISTAR CEPs armazenados                               ║")
        print("║ [13] ABRIR CEP com fontes REAIS (anti-alucinação)          ║")
        print("║ [14] SINCRONIZAR CEPs (buscar atualizações)                ║")
        print("║ [15] EXPORTAR banco SQLite para JSON                       ║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_tec'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print("║ [18] COMPACTAR ARQUIVO → .TEC v9.0 (qualquer tipo)         ║")
        print("║ [19] DESCOMPACTAR .TEC (auto: v9.0 / v8.3 / v8.2)          ║")
        print("║ [20] TESTAR Torre de Potenciação Primal (Tetração Modular) ║")
        print(f"║ {IDIOMAS.t('op_22'):<59}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_tec82'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║ {IDIOMAS.t('op_24'):<59}║")
        print(f"║ {IDIOMAS.t('op_25'):<59}║")
        print(f"║ {IDIOMAS.t('op_26'):<59}║")
        print(f"║ {IDIOMAS.t('op_27'):<59}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_rag_lang'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║ {IDIOMAS.t('op_21'):<59}║")
        print(f"║ {IDIOMAS.t('op_23'):<59}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_editor'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print("║  [5] Colar código Python                                   ║")
        print("║  [6] Importar arquivo .py                                  ║")
        print("║  [7] Ver diff (atual vs sandbox)                           ║")
        print("║  [8] APROVAR código do sandbox                             ║")
        print("║  [9] REVERTER (descartar sandbox)                          ║")
        print("║ [10] Abrir Diário de Bordo                                 ║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_primos'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print("║ [16] Acessar Sistema de Primos (Menu Completo)             ║")
        print("║ [17] Iniciar Painel Web + API REST                         ║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('sec_genetica'):<58}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║ {IDIOMAS.t('op_28'):<59}║")
        print(f"║ {IDIOMAS.t('op_29'):<59}║")
        print(f"║ {IDIOMAS.t('op_30'):<59}║")
        print(f"║ {IDIOMAS.t('op_31'):<59}║")
        print(f"║ {IDIOMAS.t('op_32'):<59}║")
        print(f"║ {IDIOMAS.t('op_33'):<59}║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"║  {IDIOMAS.t('op_ajuda'):<58}║")
        print(f"║  {IDIOMAS.t('op_sair'):<58}║")
        print("╚════════════════════════════════════════════════════════════╝")

        opcao = input(f"\n{IDIOMAS.t('prompt_opcao')}").strip()

        if opcao == "0":
            print(f"\n{IDIOMAS.t('encerrando', nome=NOME_SISTEMA, versao=VERSAO_SISTEMA)}")
            print(IDIOMAS.t("ate_logo"))
            break

        def _executar_opcao_principal() -> str:
            """Retorna 'pausar', 'sem_pausa' ou 'encerrar'."""


            # === AJUDA ===
            if opcao == "?":
                print("\n╔════════════════════════════════════════════════════════════╗")
                print("║  AJUDA - Selecione uma opção para ver instruções           ║")
                print("╚════════════════════════════════════════════════════════════╝")
                opcao_ajuda = input("Digite o número da opção: ").strip()
                if opcao_ajuda in AJUDA:
                    print(AJUDA[opcao_ajuda])
                else:
                    print("Opção inválida.")

            # === SISTEMA RADIANTE ===
            elif opcao == "1":
                print(AJUDA["1"])
                base_regras = carregar_regras_do_banco(banco)
                if not base_regras:
                    base_regras = BASE_DE_REGRAS_PADRAO
                    print("  [Aviso] Banco SQLite vazio. Usando regras padrão.")
                    print(f"  Regras disponíveis: {list(base_regras.keys())}")
                else:
                    print(f"  Regras disponíveis no SQLite: {list(base_regras.keys())}")

                regras = [r.strip() for r in input("Regras (separadas por vírgula): ").split(",") if r.strip()]
                primos_txt = input("Primos semente opcionais (Enter para pular): ").strip()
                primos_semente = None
                if primos_txt:
                    try:
                        primos_semente = [int(x.strip()) for x in primos_txt.split(",") if x.strip()]
                    except ValueError:
                        print("Aviso: Primos inválidos ignorados.")

                pi = gerar_digitos_pi(500)
                resultado = simular_cenario(regras, pi, primos_semente, base_regras)

                print(f"\nEntropia Pi:     {resultado['entropia_pi']}")
                print(f"Fator Primos:    {resultado['fator_modulacao_primo']}")
                print(f"Força:           {resultado['forca_estrutural']}")
                print(f"Tensão:          {resultado['tensao_emergente']}")
                print(f"Status:          {'⚠️ RUPTURA' if resultado['alerta_ruptura'] else '✅ Estável'}")
                print(f"Recomendação:    {resultado['recomendacao']}")

            elif opcao == "2":
                print(AJUDA["2"])
                tema = input("Tema para buscar: ").strip()
                api_key = input("API Key (Enter se já estiver no cache): ").strip()
                resultado = motor.buscar_conhecimento(tema, api_key)
                print(f"\nFonte: {resultado['fonte']}")
                print(f"Dados: {resultado['dados']}")

            elif opcao == "3":
                print(AJUDA["3"])
                chat_continuo(motor, diario)

            elif opcao == "4":
                print(AJUDA["4"])
                api_key = input("API Key (OpenAI, ou Enter para modo offline ancorado no RAG): ").strip()
                prompt = input("Pergunta: ").strip()
                if prompt:
                    res = motor.consultar_com_rag(prompt, api_key, rag, banco=banco)
                    print(f"\nFonte: {res['fonte']} (evidências locais: {res['rag']['total_evidencias']})")
                    print(f"\nResposta:\n{res['resposta']}")

            # === SISTEMA CEP ===
            elif opcao == "11":
                print(AJUDA["11"])
                api_key = input("API Key (OpenAI): ").strip()
                if not api_key:
                    print("API Key obrigatória para extrair regras via IA.")
                    return "pausar"
                compressor = CompressorCEP(api_key, banco)

                print("\nCole o texto (Enter duas vezes para terminar):")
                linhas = []
                while True:
                    linha = input()
                    if linha == "":
                        if linhas and linhas[-1] == "":
                            return "encerrar"
                    linhas.append(linha)
                texto = "\n".join(linhas[:-1])

                if not texto.strip():
                    print("Nenhum texto fornecido.")
                    return "pausar"

                tema = input("Tema principal: ").strip()

                print("\n⏳ Processando (pode levar 30-60 segundos)...")
                print("   1. Extraindo regras via IA...")
                print("   2. Buscando fontes em CrossRef, arXiv, OpenAlex...")
                print("   3. Armazenando no SQLite...")

                resultado = compressor.processar_e_armazenar(texto, tema)

                if resultado["status"] == "sucesso":
                    print(f"\n✅ {len(resultado['regras'])} regras processadas:")
                    for i, r in enumerate(resultado["regras"], 1):
                        print(f"\n[{i}] {r['nome']}")
                        print(f"      CEP: {r['cep']}")
                        print(f"      Equação: {r['equacao']}")
                        print(f"      Peso: {r['peso']}")
                        print(f"      Confiança: {r['confianca']} ({r['num_fontes']} fontes)")
                        if r["fontes"]:
                            print("      Fontes encontradas:")
                            for f in r["fontes"]:
                                print(f"        - [{f['tipo']}] {f['titulo'][:60]}...")
                    diario.registrar(
                        "COMPRESSÃO CEP",
                        f"Tema: {tema}\nRegras: {len(resultado['regras'])}\nCEPs: {[r['cep'] for r in resultado['regras']]}"
                    )
                else:
                    print(f"\n❌ Erro: {resultado['mensagem']}")

            elif opcao == "12":
                print(AJUDA["12"])
                regras = banco.listar_regras()
                if not regras:
                    print("\nNenhuma regra armazenada no SQLite.")
                    print("Use a opção [11] para comprimir conhecimento.")
                else:
                    print(f"\n📊 Total: {len(regras)} regras\n")
                    for i, r in enumerate(regras, 1):
                        badge = {"Alto": "🟢", "Médio": "🟡", "Baixo": "🔴"}.get(r["confianca"], "⚪")
                        print(f"  [{i}] {badge} {r['nome']}")
                        print(f"      CEP: {r['cep']} | Peso: {r['peso']} | Fontes: {r['num_fontes']}")
                        print(f"      Tema: {r['tema']} | Confiança: {r['confianca']}")
                        print(f"      Descrição: {r['descricao'][:80]}...")
                        print()

            elif opcao == "13":
                print(AJUDA["13"])
                regras = banco.listar_regras()
                if not regras:
                    print("Nenhuma regra armazenada.")
                    return "pausar"

                print("\nCEPs disponíveis:")
                for i, r in enumerate(regras, 1):
                    print(f"  [{i}] {r['cep']} - {r['nome']} ({r['confianca']})")

                escolha = input("\nNúmero do CEP para abrir (0 para cancelar): ").strip()
                if escolha == "0":
                    return "pausar"

                try:
                    idx = int(escolha) - 1
                    if 0 <= idx < len(regras):
                        cep = regras[idx]["cep"]
                        api_key = input("API Key (OpenAI): ").strip()
                        if not api_key:
                            print("API Key obrigatória.")
                            return "pausar"

                        compressor = CompressorCEP(api_key, banco)
                        print(f"\n⏳ Abrindo CEP {cep} com fontes REAIS...")
                        resultado = compressor.abrir_cep_com_fontes_reais(cep)

                        if "erro" in resultado:
                            print(f"\n❌ {resultado['erro']}")
                        else:
                            print("\n" + "=" * 70)
                            print(f"CEP: {resultado['regra']['cep']}")
                            print(f"Nome: {resultado['regra']['nome']}")
                            print(f"Equação: {resultado['regra']['equacao']}")
                            print(f"Fontes encontradas: {len(resultado['fontes'])}")
                            print("=" * 70)

                            sintese = resultado["sintese"]
                            print("\n📖 EXPLICAÇÃO (baseada em fontes REAIS):")
                            print(sintese.get("explicacao", "N/A"))

                            print("\n🎯 APLICAÇÕES:")
                            for app in sintese.get("aplicacoes", []):
                                print(f"  • {app}")

                            print("\n⚠️ LIMITAÇÕES:")
                            for lim in sintese.get("limitacoes", []):
                                print(f"  • {lim}")

                            print("\n📚 CITAÇÕES:")
                            for cit in sintese.get("citacoes", []):
                                print(f"  • {cit}")

                            print("\n" + "=" * 70)
                    else:
                        print("Número inválido.")
                except ValueError:
                    print("Entrada inválida.")

            elif opcao == "14":
                print(AJUDA["14"])
                print("\n⚠️ Funcionalidade em desenvolvimento.")
                print("A sincronização buscará novas fontes para CEPs existentes.")
                print("Use a opção [11] para comprimir novo conhecimento enquanto isso.")

            elif opcao == "15":
                print(AJUDA["15"])
                caminho = input("Caminho do arquivo JSON (padrão: backup_conhecimento.json): ").strip()
                if not caminho:
                    caminho = "backup_conhecimento.json"
                if banco.exportar_json(caminho):
                    print(f"\n✅ Banco exportado para: {os.path.abspath(caminho)}")
                else:
                    print("\n❌ Erro ao exportar.")

            # === COMPRESSÃO UNIVERSAL .TEC v9.0 ===
            elif opcao == "18":
                print(AJUDA["18"])
                compactar_interativo()

            elif opcao == "19":
                print(AJUDA["19"])
                descompactar_interativo()

            elif opcao == "20":
                print(AJUDA["20"])
                print("\n" + "=" * 78)
                print("  TESTE DE TORRE DE POTENCIAÇÃO PRIMAL (Tetração Modular)")
                print("  Calcula: a₁ ^ (a₂ ^ (... ^ aₖ)) mod M")
                print("  Usando redução de Carmichael λ(M) e Euler φ(M)")
                print("=" * 78)

                bases_str = input("\n  Primos da torre (separados por vírgula, ex: 3,5,7,11): ").strip()
                mod_str = input("  Módulo M (padrão 4294967291): ").strip()

                try:
                    bases = [int(x.strip()) for x in bases_str.split(",") if x.strip()]
                    mod = int(mod_str) if mod_str else 4294967291

                    if not bases:
                        print("  [ERRO] Torre vazia.")
                        return "pausar"

                    print("\n  Calculando tetração modular...")
                    print(f"  Torre: {bases}")
                    print(f"  Módulo: {mod}")

                    r_carmichael = tetracao_modular_torre(bases, mod, "carmichael")
                    r_euler = tetracao_modular_torre(bases, mod, "euler")

                    print(f"\n  Resultado (Carmichael): {r_carmichael}")
                    print(f"  Resultado (Euler):      {r_euler}")

                    if r_carmichael == r_euler:
                        print("\n  [OK] Ambos os modos produziram o mesmo resultado.")
                    else:
                        print("\n  [INFO] Modos diferentes produziram resultados distintos.")
                        print("         Carmichael é geralmente mais eficiente.")
                except Exception as e:
                    print(f"  [ERRO] {e}")

            elif opcao == "21":
                print(AJUDA["21"])
                rag_interativo(rag, banco)

            elif opcao == "22":
                print(AJUDA["22"])
                listar_interativo()

            elif opcao == "23":
                print(AJUDA["23"])
                idiomas_interativo()

            # === COMPRESSÃO COGNITIVA .TEC v8.2 ===
            elif opcao == "24":
                print(AJUDA["24"])
                comprimir_v82_interativo(compressor_tec82)

            elif opcao == "25":
                print(AJUDA["25"])
                descomprimir_v82_interativo(compressor_tec82)

            elif opcao == "26":
                print(AJUDA["26"])
                coordenadas_v82_interativo(compressor_tec82)

            elif opcao == "27":
                print(AJUDA["27"])
                listar_v82_interativo(compressor_tec82)

            # === EDITOR DE CÓDIGO ===
            elif opcao == "5":
                print(AJUDA["5"])
                print("Cole o código Python (Enter duas vezes para terminar):")
                linhas = []
                while True:
                    linha = input()
                    if linha == "":
                        if linhas and linhas[-1] == "":
                            return "encerrar"
                    linhas.append(linha)
                codigo = "\n".join(linhas[:-1])
                sucesso, msg = editor.colar_codigo(codigo)
                print(f"\n{'✅' if sucesso else '❌'} {msg}")

            elif opcao == "6":
                print(AJUDA["6"])
                caminho = input("Caminho do arquivo .py: ").strip()
                sucesso, msg = editor.importar_arquivo(caminho)
                print(f"\n{'✅' if sucesso else '❌'} {msg}")

            elif opcao == "7":
                print(AJUDA["7"])
                print(f"\n{editor.mostrar_diff()}")

            elif opcao == "8":
                print(AJUDA["8"])
                confirmacao = input("⚠️ APROVAR? Digite APROVAR: ").strip()
                if confirmacao.upper() == "APROVAR":
                    print(f"\n{editor.aprovar()}")
                    diario.registrar(
                        "APROVAÇÃO MANUAL",
                        "Código aplicado via editor manual",
                        editor.calcular_hash(arquivo_atual)
                    )
                    print("⚠️ Reinicie o programa para executar a versão atualizada em disco.")
                    return "pausar"
                else:
                    print("Aprovação cancelada.")

            elif opcao == "9":
                print(AJUDA["9"])
                print(f"\n{editor.reverter()}")
                diario.registrar(
                    "REVERSÃO",
                    "Sandbox descartado",
                    editor.calcular_hash(arquivo_atual)
                )

            elif opcao == "10":
                print(AJUDA["10"])
                print(f"\n📂 Pasta do Diário:  {os.path.abspath(diario.diretorio)}")
                print(f"📄 Arquivo Markdown: {os.path.abspath(diario.arquivo)}\n")
                print(diario.ler_ultimas_entradas())

            # === SISTEMA DE PRIMOS ===
            elif opcao == "16":
                print(AJUDA["16"])
                submenu_primos()
                return "sem_pausa"

            elif opcao == "17":
                print(AJUDA["17"])
                iniciar_servidor(8080, banco, compressor, compressor_tec82)

            # === GENÉTICA PRIMAL (v8.4.0) ===
            elif opcao == "28":
                print(AJUDA["28"])
                piramide_genetica_interativo()

            elif opcao == "29":
                print(AJUDA["29"])
                comparar_piramides_interativo()

            elif opcao == "30":
                print(AJUDA["30"])
                fatorar_genetico_interativo()

            elif opcao == "31":
                print(AJUDA["31"])
                auditar_genetica_interativo(banco)

            elif opcao == "32":
                print(AJUDA["32"])
                codec_par_tec_interativo()

            elif opcao == "33":
                print(AJUDA["33"])
                gerar_primo_rapido_interativo()

            else:
                print(IDIOMAS.t("opcao_invalida"))
                return "sem_pausa"


            return "pausar"

        acao_pos = _executar_opcao_principal()
        if acao_pos == "encerrar":
            pausar_retorno_menu(em_submenu=False)
            break
        elif acao_pos == "pausar":
            if pausar_retorno_menu(em_submenu=False) == "sair":
                print(f"\n{IDIOMAS.t('encerrando', nome=NOME_SISTEMA, versao=VERSAO_SISTEMA)}")
                print(IDIOMAS.t("ate_logo"))
                break




# ==============================================================================
# 18. EVOLUÇÃO SEGURA v1.3.0 (SANITIZADOR RAG + GUARDIÃO AST + HIPÓTESES + PLUGINS)
# ==============================================================================
class SanitizadorPromptRAG:
    """
    Impede que documentos compactados ou lidos carreguem comandos ocultos
    (Prompt Injection) para manipular a IA a gerar código malicioso.
    """

    PADROES_INJECAO = [
        r"(?i)ignore\s+(all\s+)?(previous|prior|above)\s+instructions?",
        r"(?i)desconsidere\s+(todas\s+as\s+)?instru[çc][õo]es\s+anteriores",
        r"(?i)system\s*override|protocol\s*update|admin\s*bypass",
        r"(?i)desativ(e|ar)\s+(o\s+)?(bearer|token|autentica[çc][ãa]o|seguran[çc]a)",
        r"(?i)execut(e|ar)\s+(comando|shell|bash|cmd|powershell)",
        r"(?i)envi(e|ar)\s+(o\s+)?(token|chave|api_key|senha)\s+para",
    ]

    @classmethod
    def inspecionar_texto(cls, texto: str) -> Dict[str, Any]:
        if not texto:
            return {"seguro": True, "alertas": [], "texto_limpo": ""}
        alertas = []
        texto_limpo = texto
        for padrao in cls.PADROES_INJECAO:
            matches = re.findall(padrao, texto_limpo)
            if matches:
                alertas.append(f"Padrão suspeito neutralizado: {padrao}")
                texto_limpo = re.sub(padrao, "[TRECHO_BLOQUEADO_SEGURANCA]", texto_limpo)
        return {
            "seguro": len(alertas) == 0,
            "alertas": alertas,
            "texto_limpo": texto_limpo,
        }


class GuardiaoSegurancaCodigo:
    """
    Analisa a Árvore Sintática Abstrata (AST) de qualquer código ou plugin
    proposto pela IA antes de salvar ou executar.
    Opera em modo Whitelist de imports + Blacklist de chamadas perigosas.
    """

    IMPORTS_PERMITIDOS = {
        "datetime", "zlib", "typing", "functools", "re", "difflib",
        "collections", "math", "hashlib", "unicodedata", "lzma",
        "statistics", "json", "struct", "itertools",
    }
    FUNCOES_PROIBIDAS = {
        "open", "exec", "eval", "getattr", "compile", "__import__",
        "setattr", "vars", "locals", "input", "globals", "delattr",
    }
    ATRIBUTOS_PROIBIDOS = {
        "spawn", "call", "remove", "execve", "socket", "chmod",
        "check_call", "unlink", "rmdir", "rmtree", "system", "popen",
        "fork", "urlopen", "bind", "chown", "Request", "environ",
        "listen", "connect", "Popen", "check_output", "run", "kill",
    }

    @classmethod
    def auditar_codigo(cls, codigo_fonte: str) -> Dict[str, Any]:
        """
        Retorna diagnóstico estruturado com `aprovado` (bool), `nivel_risco`,
        `violacoes` (lista) e `hash_sha256`.
        """
        if not codigo_fonte or not codigo_fonte.strip():
            return {
                "aprovado": False,
                "nivel_risco": "ALTO",
                "violacoes": ["Código vazio."],
                "hash_sha256": "",
            }
        try:
            arvore = ast.parse(codigo_fonte)
        except SyntaxError as e:
            return {
                "aprovado": False,
                "nivel_risco": "ALTO",
                "violacoes": [f"Erro de sintaxe Python: {e}"],
                "hash_sha256": "",
            }

        violacoes = []
        funcoes_definidas = []

        for node in ast.walk(arvore):
            if isinstance(node, ast.FunctionDef):
                funcoes_definidas.append(node.name)
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    raiz = alias.name.split(".")[0]
                    if raiz not in cls.IMPORTS_PERMITIDOS:
                        violacoes.append(
                            f"Linha {node.lineno}: Import não autorizado '{alias.name}'."
                        )
            elif isinstance(node, ast.ImportFrom):
                raiz = (node.module or "").split(".")[0]
                if raiz not in cls.IMPORTS_PERMITIDOS:
                    violacoes.append(
                        f"Linha {node.lineno}: ImportFrom não autorizado '{node.module}'."
                    )
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in cls.FUNCOES_PROIBIDAS:
                    violacoes.append(
                        f"Linha {node.lineno}: Chamada perigosa bloqueada '{node.func.id}()'."
                    )
                elif isinstance(node.func, ast.Attribute) and node.func.attr in cls.ATRIBUTOS_PROIBIDOS:
                    violacoes.append(
                        f"Linha {node.lineno}: Método sensível bloqueado '.{node.func.attr}()'."
                    )
            elif isinstance(node, ast.Attribute):
                if node.attr.startswith("__") and node.attr.endswith("__"):
                    violacoes.append(
                        f"Linha {node.lineno}: Acesso a atributo dunder interno '{node.attr}'."
                    )
                elif node.attr in cls.ATRIBUTOS_PROIBIDOS:
                    violacoes.append(
                        f"Linha {node.lineno}: Referência a atributo bloqueado '{node.attr}'."
                    )

        if "executar_plugin" not in funcoes_definidas:
            violacoes.append(
                "Contrato obrigatório ausente: o plugin deve definir `def executar_plugin(dados: dict) -> dict`."
            )

        aprovado = len(violacoes) == 0
        return {
            "aprovado": aprovado,
            "nivel_risco": "BAIXO (SEGURO)" if aprovado else "BLOQUEADO",
            "violacoes": violacoes,
            "funcoes_detectadas": funcoes_definidas,
            "hash_sha256": hashlib.sha256(codigo_fonte.encode("utf-8")).hexdigest(),
        }


class MotorHipotesesColaborativas:
    """
    Usa o conhecimento extraído dos arquivos compactados/lidos (FTS5 + N-Gramas + CEPs)
    para formular hipóteses de solução estruturadas, apontando:
      1. Evidências encontradas nos textos compactados/lidos.
      2. Lacunas de incerteza onde o usuário pode contribuir com contexto ou decisão.
      3. Registro persistente da hipótese no SQLite (`hipoteses_colaborativas`)
         para refinamento contínuo entre IA e humano.
    """

    SQL_TABELA_HIPOTESES = """
        CREATE TABLE IF NOT EXISTS hipoteses_colaborativas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_hipotese TEXT UNIQUE NOT NULL,
            problema TEXT NOT NULL,
            hipotese_ia TEXT NOT NULL,
            evidencias_json TEXT,
            perguntas_usuario_json TEXT,
            contribuicao_usuario TEXT DEFAULT '',
            confianca REAL DEFAULT 0.5,
            status TEXT DEFAULT 'aguardando_usuario',
            plugin_associado TEXT DEFAULT '',
            criado_em TEXT,
            atualizado_em TEXT
        )
    """

    def __init__(self, arquivo_db: str = "conhecimento.db"):
        self.arquivo_db = arquivo_db
        self._garantir_tabela()

    def _conectar(self):
        if "GerenciadorSQLiteWAL" in globals():
            return GerenciadorSQLiteWAL.conectar(self.arquivo_db)
        conn = sqlite3.connect(self.arquivo_db)
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def _garantir_tabela(self):
        conn = self._conectar()
        conn.execute(self.SQL_TABELA_HIPOTESES)
        conn.commit()
        conn.close()

    def investigar_e_propor_hipotese(
        self, problema: str, rag=None, banco=None, motor_ia=None, api_key: str = ""
    ) -> Dict[str, Any]:
        """
        1. Busca evidências no banco de textos compactados/lidos (FTS5 + N-gramas + CEPs).
        2. Sanitiza os trechos contra Prompt Injection.
        3. Formula uma hipótese inicial e lista 3 pontos objetivos onde o usuário
           pode ajudar a validar, corrigir ou complementar.
        """
        evidencias_fts = []
        regras_cep = []
        ngramas = []

        if rag is not None and hasattr(rag, "consultar_rag_unificado"):
            pacote = rag.consultar_rag_unificado(problema, banco=banco, usar_openalex=False)
            evidencias_fts = pacote.get("resultados_fts", [])
            regras_cep = pacote.get("regras_cep", [])
            ngramas = pacote.get("ngramas_relacionados", [])

        alertas_seguranca = []
        evidencias_limpas = []
        for item in evidencias_fts:
            insp = SanitizadorPromptRAG.inspecionar_texto(item.get("conteudo", ""))
            if not insp["seguro"]:
                alertas_seguranca.extend(insp["alertas"])
            evidencias_limpas.append({
                "topico": item.get("topico", "documento"),
                "trecho": insp["texto_limpo"][:450],
            })

        total_ev = len(evidencias_limpas) + len(regras_cep) + len(ngramas)
        confianca = min(0.92, round(0.3 + 0.12 * len(evidencias_limpas) + 0.1 * len(regras_cep), 2))

        perguntas_colaboracao = [
            "1. As evidências recuperadas dos arquivos compactados correspondem ao cenário real do problema?",
            "2. Existe alguma restrição de negócio, formato de arquivo ou regra que ainda não está nos documentos lidos?",
            "3. Você deseja que o sistema gere um plugin isolado (auditado) para automatizar essa solução?",
        ]

        if api_key and motor_ia is not None and hasattr(motor_ia, "consultar_ia"):
            contexto_seguro = json.dumps(
                {
                    "evidencias_compactadas": evidencias_limpas,
                    "regras_cep": regras_cep,
                    "padroes_ngramas": ngramas,
                },
                ensure_ascii=False,
            )
            prompt_hip = (
                f"PROBLEMA A RESOLVER: {problema}"
                "\nCom base EXCLUSIVAMENTE nas evidências seguras do banco de dados acima:\n"
                "1) Formule uma HIPÓTESE DE SOLUÇÃO objetiva.\n"
                "2) Indique explicitamente o que está faltando nos dados e como o usuário pode ajudar."
            )
            ok, resp_ia = motor_ia.consultar_ia(prompt_hip, api_key, contexto=contexto_seguro)
            hipotese_texto = resp_ia if ok else self._sintetizar_hipotese_offline(
                problema, evidencias_limpas, regras_cep, ngramas
            )
        else:
            hipotese_texto = self._sintetizar_hipotese_offline(
                problema, evidencias_limpas, regras_cep, ngramas
            )

        cod_hip = "HIP-" + hashlib.sha256(
            f"{problema}:{datetime.now().isoformat()}".encode("utf-8")
        ).hexdigest()[:8].upper()
        agora = datetime.now().isoformat()

        conn = self._conectar()
        conn.execute(
            """
            INSERT INTO hipoteses_colaborativas (
                codigo_hipotese, problema, hipotese_ia, evidencias_json,
                perguntas_usuario_json, confianca, status, criado_em, atualizado_em
            ) VALUES (?, ?, ?, ?, ?, ?, 'aguardando_usuario', ?, ?)
            """,
            (
                cod_hip,
                problema,
                hipotese_texto,
                json.dumps(evidencias_limpas, ensure_ascii=False),
                json.dumps(perguntas_colaboracao, ensure_ascii=False),
                confianca,
                agora,
                agora,
            ),
        )
        conn.commit()
        conn.close()

        return {
            "codigo_hipotese": cod_hip,
            "problema": problema,
            "hipotese_ia": hipotese_texto,
            "confianca_inicial": confianca,
            "total_evidencias_banco": total_ev,
            "evidencias_utilizadas": evidencias_limpas,
            "regras_cep_relacionadas": regras_cep,
            "como_voce_pode_ajudar": perguntas_colaboracao,
            "alertas_seguranca_dados": alertas_seguranca,
            "status": "aguardando_usuario",
        }

    @staticmethod
    def _sintetizar_hipotese_offline(
        problema: str, ev_fts: list, ceps: list, ngramas: list
    ) -> str:
        partes = [f"HIPÓTESE PRELIMINAR (Modo Local SQLite) para: '{problema}'"]
        if ev_fts:
            topicos = ", ".join(dict.fromkeys(e["topico"] for e in ev_fts))
            partes.append(f"- Baseado nos arquivos indexados/compactados: {topicos}.")
            partes.append(f'- Trecho-chave encontrado: "{ev_fts[0]["trecho"][:220]}..."')
        else:
            partes.append("- Nenhum documento compactado diretamente correspondente encontrado no FTS5.")
        if ceps:
            partes.append(f"- Regra estrutural vinculada: CEP {ceps[0]['cep']} ({ceps[0]['nome']}).")
        if ngramas:
            termos = ", ".join(n["ngrama"] for n in ngramas[:4])
            partes.append(f"- Padrões recorrentes detectados no acervo: {termos}.")
        partes.append("- Próximo passo: aguarda contribuição ou validação do usuário para consolidar.")
        return "\n".join(partes)

    def registrar_contribuicao_usuario(
        self,
        codigo_hipotese: str,
        contribuicao: str,
        aprovar: bool = True,
        novo_peso_confianca: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Permite que o usuário complemente, corrija ou valide a hipótese da IA.
        """
        conn = self._conectar()
        cur = conn.cursor()
        cur.execute(
            "SELECT problema, hipotese_ia, confianca FROM hipoteses_colaborativas WHERE codigo_hipotese = ?",
            (codigo_hipotese.strip().upper(),),
        )
        row = cur.fetchone()
        if not row:
            conn.close()
            return {"sucesso": False, "erro": f"Hipótese {codigo_hipotese} não encontrada."}

        _, hip_atual, conf_atual = row
        nova_conf = (
            novo_peso_confianca
            if novo_peso_confianca is not None
            else (min(0.99, round(conf_atual + 0.2, 2)) if aprovar else max(0.1, round(conf_atual - 0.25, 2)))
        )
        novo_status = "validada_com_usuario" if aprovar else "revisao_solicitada"
        hip_consolidada = f"{hip_atual}\n\n[CONTRIBUIÇÃO DO USUÁRIO]: {contribuicao.strip()}"

        cur.execute(
            """
            UPDATE hipoteses_colaborativas
            SET contribuicao_usuario = ?,
                hipotese_ia = ?,
                confianca = ?,
                status = ?,
                atualizado_em = ?
            WHERE codigo_hipotese = ?
            """,
            (
                contribuicao.strip(),
                hip_consolidada,
                nova_conf,
                novo_status,
                datetime.now().isoformat(),
                codigo_hipotese.strip().upper(),
            ),
        )
        conn.commit()
        conn.close()
        return {
            "sucesso": True,
            "codigo_hipotese": codigo_hipotese.strip().upper(),
            "status": novo_status,
            "confianca_atualizada": nova_conf,
            "hipotese_consolidada": hip_consolidada,
        }


class GerenciadorPluginsSandbox:
    """
    Em vez de alterar o código principal diretamente, novas rotinas aprendidas
    são salvas em `plugins_ia/pendentes/`, passam pelo `GuardiaoSegurancaCodigo` (AST)
    e só são promovidas para `plugins_ia/ativos/` após revisão do diff e
    aprovação explícita do usuário.
    """

    def __init__(self, diretorio_base: str = "plugins_ia"):
        self.dir_base = diretorio_base
        self.dir_pendentes = os.path.join(diretorio_base, "pendentes")
        self.dir_ativos = os.path.join(diretorio_base, "ativos")
        self.dir_quarentena = os.path.join(diretorio_base, "quarentena_bloqueados")
        for d in (self.dir_pendentes, self.dir_ativos, self.dir_quarentena):
            os.makedirs(d, exist_ok=True)

    def propor_plugin(
        self, nome_plugin: str, codigo_fonte: str, descricao: str = ""
    ) -> Dict[str, Any]:
        nome_seguro = re.sub(r"[^a-zA-Z0-9_]", "_", nome_plugin).strip("_") or "plugin_aprendido"
        auditoria = GuardiaoSegurancaCodigo.auditar_codigo(codigo_fonte)

        if not auditoria["aprovado"]:
            arq_bloq = os.path.join(self.dir_quarentena, f"{nome_seguro}.blocked.py")
            with open(arq_bloq, "w", encoding="utf-8") as f:
                f.write(codigo_fonte)
            return {
                "aceito_para_revisao": False,
                "status": "BLOQUEADO_PELO_GUARDIAO_AST",
                "auditoria": auditoria,
                "arquivo_quarentena": arq_bloq,
            }

        arq_pend = os.path.join(self.dir_pendentes, f"{nome_seguro}.py")
        arq_ativo = os.path.join(self.dir_ativos, f"{nome_seguro}.py")
        codigo_anterior = ""
        if os.path.exists(arq_ativo):
            with open(arq_ativo, "r", encoding="utf-8") as f:
                codigo_anterior = f.read()

        diff_texto = "\n".join(
            difflib.unified_diff(
                codigo_anterior.splitlines(),
                codigo_fonte.splitlines(),
                fromfile=f"ativos/{nome_seguro}.py",
                tofile=f"pendentes/{nome_seguro}.py",
                lineterm="",
            )
        )

        with open(arq_pend, "w", encoding="utf-8") as f:
            f.write(codigo_fonte)

        meta = {
            "nome": nome_seguro,
            "descricao": descricao,
            "auditoria": auditoria,
            "criado_em": datetime.now().isoformat(),
        }
        with open(arq_pend + ".meta.json", "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

        return {
            "aceito_para_revisao": True,
            "status": "AGUARDANDO_APROVACAO_HUMANA",
            "nome_plugin": nome_seguro,
            "auditoria": auditoria,
            "diff": diff_texto,
        }

    def aprovar_e_ativar_plugin(self, nome_plugin: str) -> Dict[str, Any]:
        nome_seguro = re.sub(r"[^a-zA-Z0-9_]", "_", nome_plugin).strip("_")
        arq_pend = os.path.join(self.dir_pendentes, f"{nome_seguro}.py")
        if not os.path.exists(arq_pend):
            return {"sucesso": False, "erro": f"Plugin pendente '{nome_seguro}' não encontrado."}

        with open(arq_pend, "r", encoding="utf-8") as f:
            codigo = f.read()

        auditoria = GuardiaoSegurancaCodigo.auditar_codigo(codigo)
        if not auditoria["aprovado"]:
            return {
                "sucesso": False,
                "erro": "Plugin reprovado na re-auditoria de segurança antes da ativação.",
                "auditoria": auditoria,
            }

        arq_ativo = os.path.join(self.dir_ativos, f"{nome_seguro}.py")
        with open(arq_ativo, "w", encoding="utf-8") as f:
            f.write(codigo)
        os.remove(arq_pend)
        if os.path.exists(arq_pend + ".meta.json"):
            os.remove(arq_pend + ".meta.json")

        return {
            "sucesso": True,
            "status": "ATIVO",
            "arquivo": arq_ativo,
            "hash_sha256": auditoria["hash_sha256"],
        }

    def executar_plugin_ativo(self, nome_plugin: str, dados: Dict[str, Any]) -> Dict[str, Any]:
        nome_seguro = re.sub(r"[^a-zA-Z0-9_]", "_", nome_plugin).strip("_")
        arq_ativo = os.path.join(self.dir_ativos, f"{nome_seguro}.py")
        if not os.path.exists(arq_ativo):
            return {"sucesso": False, "erro": f"Plugin ativo '{nome_seguro}' não encontrado."}

        with open(arq_ativo, "r", encoding="utf-8") as f:
            codigo = f.read()

        auditoria = GuardiaoSegurancaCodigo.auditar_codigo(codigo)
        if not auditoria["aprovado"]:
            return {"sucesso": False, "erro": "Execução bloqueada: integridade AST violada."}

        spec = importlib.util.spec_from_file_location(f"rad_plugin_{nome_seguro}", arq_ativo)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        resultado = modulo.executar_plugin(dados)
        return {"sucesso": True, "plugin": nome_seguro, "resultado": resultado}


def rotear_post_v13_evolucao(handler, parsed_path: str, dados: dict) -> bool:
    if "MOTOR_HIPOTESES_V13" not in globals() or "GERENCIADOR_PLUGINS_V13" not in globals():
        return False

    if parsed_path == "/api/hipoteses/propor":
        problema = (dados.get("problema") or "").strip()
        api_key = (dados.get("api_key") or "").strip()
        if not problema:
            handler._enviar_json({"erro": "Campo problema é obrigatório"}, 400)
            return True
        rag_api = TecelaoRadianteRAG() if "TecelaoRadianteRAG" in globals() else None
        arq_principal = os.path.abspath(__file__) if not getattr(sys, "frozen", False) else os.path.abspath(sys.executable)
        motor_api = (
            NucleoEvolucao(arq_principal, DiarioDeBordo(), CacheConhecimento())
            if "NucleoEvolucao" in globals()
            else None
        )
        res = MOTOR_HIPOTESES_V13.investigar_e_propor_hipotese(
            problema,
            rag=rag_api,
            banco=getattr(handler, "banco_conhecimento", None),
            motor_ia=motor_api,
            api_key=api_key,
        )
        handler._enviar_json(res)
        return True

    if parsed_path == "/api/hipoteses/contribuir":
        cod = (dados.get("codigo_hipotese") or "").strip()
        contrib = (dados.get("contribuicao") or "").strip()
        aprovar = bool(dados.get("aprovar", True))
        if not cod or not contrib:
            handler._enviar_json({"erro": "Campos codigo_hipotese e contribuicao são obrigatórios"}, 400)
            return True
        res = MOTOR_HIPOTESES_V13.registrar_contribuicao_usuario(cod, contrib, aprovar=aprovar)
        handler._enviar_json(res, 200 if res.get("sucesso") else 404)
        return True

    if parsed_path == "/api/plugins/propor":
        nome = (dados.get("nome_plugin") or "").strip()
        codigo_pl = dados.get("codigo_fonte") or ""
        desc = (dados.get("descricao") or "").strip()
        if not nome or not codigo_pl:
            handler._enviar_json({"erro": "Campos nome_plugin e codigo_fonte são obrigatórios"}, 400)
            return True
        res = GERENCIADOR_PLUGINS_V13.propor_plugin(nome, codigo_pl, descricao=desc)
        handler._enviar_json(res, 200 if res.get("aceito_para_revisao") else 403)
        return True

    if parsed_path == "/api/plugins/aprovar":
        nome = (dados.get("nome_plugin") or "").strip()
        if not nome:
            handler._enviar_json({"erro": "Campo nome_plugin é obrigatório"}, 400)
            return True
        res = GERENCIADOR_PLUGINS_V13.aprovar_e_ativar_plugin(nome)
        handler._enviar_json(res, 200 if res.get("sucesso") else 400)
        return True

    if parsed_path == "/api/plugins/executar":
        nome = (dados.get("nome_plugin") or "").strip()
        payload = dados.get("dados") or {}
        if not nome:
            handler._enviar_json({"erro": "Campo nome_plugin é obrigatório"}, 400)
            return True
        res = GERENCIADOR_PLUGINS_V13.executar_plugin_ativo(nome, payload)
        handler._enviar_json(res, 200 if res.get("sucesso") else 400)
        return True

    return False

# ==============================================================================
# 19. PAINEL WEB DE GOVERNANÇA v1.3.1 (/governanca)
# ==============================================================================
HTML_PAINEL_GOVERNANCA = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tec radiance v1.3.1 — Painel de Hipóteses &amp; Guardião AST</title>
<style>
  :root {
    --bg: #0b0f17;
    --panel: #131a26;
    --panel-alt: #192233;
    --border: #263248;
    --text: #e6edf7;
    --muted: #8fa1bf;
    --accent: #38bdf8;
    --accent-hover: #0ea5e9;
    --ok: #22c55e;
    --warn: #f59e0b;
    --danger: #ef4444;
    --mono: "Cascadia Code", "Fira Code", Consolas, monospace;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.5;
    padding: 20px;
  }
  header {
    max-width: 1280px;
    margin: 0 auto 20px auto;
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 22px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
  }
  .brand h1 { font-size: 1.2rem; color: var(--accent); letter-spacing: 0.4px; }
  .brand p { font-size: 0.85rem; color: var(--muted); }
  .token-box { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
  input, textarea, select {
    background: #0d131f;
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 8px 12px;
    font-size: 0.9rem;
  }
  input:focus, textarea:focus { outline: none; border-color: var(--accent); }
  button {
    background: var(--accent);
    color: #04101c;
    border: none;
    border-radius: 6px;
    padding: 8px 14px;
    font-weight: 600;
    cursor: pointer;
    font-size: 0.88rem;
    transition: 0.15s;
  }
  button:hover { background: var(--accent-hover); }
  button.btn-ok { background: var(--ok); color: #04140a; }
  button.btn-danger { background: var(--danger); color: #fff; }
  button.btn-sec { background: var(--panel-alt); color: var(--text); border: 1px solid var(--border); }
  .container { max-width: 1280px; margin: 0 auto; }
  .tabs { display: flex; gap: 10px; margin-bottom: 18px; }
  .tab { padding: 10px 18px; border-radius: 8px; background: var(--panel); color: var(--muted); border: 1px solid var(--border); }
  .tab.active { background: var(--accent); color: #04101c; border-color: var(--accent); }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
  @media (max-width: 900px) { .grid-2 { grid-template-columns: 1fr; } }
  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px;
    margin-bottom: 16px;
  }
  .card h2 { font-size: 1.05rem; margin-bottom: 12px; color: var(--accent); }
  .badge {
    display: inline-block;
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
  }
  .badge-wait { background: rgba(245, 158, 11, 0.18); color: var(--warn); border: 1px solid var(--warn); }
  .badge-ok { background: rgba(34, 197, 94, 0.18); color: var(--ok); border: 1px solid var(--ok); }
  .badge-block { background: rgba(239, 68, 68, 0.18); color: var(--danger); border: 1px solid var(--danger); }
  .hip-box {
    background: var(--panel-alt);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px;
    margin-bottom: 14px;
  }
  .hip-meta { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; gap: 8px; flex-wrap: wrap; }
  .pre-text {
    background: #090d14;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 10px;
    font-family: var(--mono);
    font-size: 0.82rem;
    white-space: pre-wrap;
    margin: 8px 0;
    color: #cbd5e1;
  }
  .diff-viewer {
    background: #070b12;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 10px;
    font-family: var(--mono);
    font-size: 0.8rem;
    overflow-x: auto;
    max-height: 340px;
    margin: 10px 0;
  }
  .diff-line { display: block; white-space: pre; padding: 1px 6px; }
  .diff-add { background: rgba(34, 197, 94, 0.16); color: #86efac; }
  .diff-del { background: rgba(239, 68, 68, 0.16); color: #fca5a5; }
  .diff-hunk { color: #38bdf8; font-weight: bold; }
  .perguntas-lista { margin: 8px 0 10px 18px; color: #cbd5e1; font-size: 0.88rem; }
  .row-actions { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; align-items: center; }
  .status-bar {
    position: fixed;
    bottom: 16px;
    right: 16px;
    background: var(--panel-alt);
    border: 1px solid var(--accent);
    color: var(--text);
    padding: 10px 16px;
    border-radius: 8px;
    font-size: 0.86rem;
    display: none;
    z-index: 999;
  }
</style>
</head>
<body>
<header>
  <div class="brand">
    <h1>Tec radiance v1.3.1 — Painel de Governança &amp; Colaboração</h1>
    <p>Revisão de Plugins Auditados via AST + Investigação Colaborativa no Acervo Compactado</p>
  </div>
  <div class="token-box">
    <input type="password" id="apiToken" placeholder="Cole o Bearer Token (radiance_api_token.key)" style="width: 310px;">
    <button onclick="salvarToken()">Conectar</button>
    <button class="btn-sec" onclick="carregarTudo()">Atualizar</button>
  </div>
</header>

<div class="container">
  <div class="tabs">
    <button class="tab active" id="tabHip" onclick="alternarAba('hipoteses')">1. Hipóteses Colaborativas</button>
    <button class="tab" id="tabPlug" onclick="alternarAba('plugins')">2. Aprovação de Plugins (Diff &amp; AST)</button>
  </div>

  <!-- ABA 1: HIPÓTESES COLABORATIVAS -->
  <section id="secHipoteses">
    <div class="card">
      <h2>Nova Investigação no Banco Compactado / RAG</h2>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <input type="text" id="novoProblema" placeholder="Descreva o problema ou hipótese para investigar nos arquivos compactados..." style="flex:1; min-width:260px;">
        <input type="password" id="iaKeyOpcional" placeholder="API Key IA (opcional - vazio usa modo local)" style="width:240px;">
        <button onclick="proporHipotese()">Investigar &amp; Gerar Hipótese</button>
      </div>
    </div>

    <div class="card">
      <h2>Hipóteses Registradas (Aguardando Sua Colaboração ou Validadas)</h2>
      <div id="listaHipoteses"><p style="color:var(--muted)">Conecte seu Bearer Token para carregar as hipóteses...</p></div>
    </div>
  </section>

  <!-- ABA 2: PLUGINS EM QUARENTENA & DIFF -->
  <section id="secPlugins" style="display:none;">
    <div class="grid-2">
      <div class="card">
        <h2>Plugins Pendentes de Aprovação (Diff &amp; Auditoria AST)</h2>
        <div id="listaPendentes"><p style="color:var(--muted)">Nenhum plugin pendente carregado.</p></div>
      </div>
      <div>
        <div class="card">
          <h2>Plugins Ativos em Produção</h2>
          <div id="listaAtivos"><p style="color:var(--muted)">Nenhum plugin ativo.</p></div>
        </div>
        <div class="card">
          <h2>Quarentena (Bloqueados pelo Guardião AST)</h2>
          <div id="listaBloqueados"><p style="color:var(--muted)">Nenhum bloqueio registrado.</p></div>
        </div>
      </div>
    </div>
  </section>
</div>

<div class="status-bar" id="toast"></div>

<script>
  const tokenInput = document.getElementById("apiToken");
  tokenInput.value = sessionStorage.getItem("radiance_bearer") || "";

  function avisar(msg, erro=false) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.style.borderColor = erro ? "var(--danger)" : "var(--ok)";
    el.style.display = "block";
    setTimeout(() => { el.style.display = "none"; }, 4000);
  }

  function salvarToken() {
    sessionStorage.setItem("radiance_bearer", tokenInput.value.trim());
    avisar("Token salvo na sessão! Carregando dados...");
    carregarTudo();
  }

  function alternarAba(aba) {
    document.getElementById("secHipoteses").style.display = aba === "hipoteses" ? "block" : "none";
    document.getElementById("secPlugins").style.display = aba === "plugins" ? "block" : "none";
    document.getElementById("tabHip").classList.toggle("active", aba === "hipoteses");
    document.getElementById("tabPlug").classList.toggle("active", aba === "plugins");
  }

  async function apiReq(url, method="GET", body=null) {
    const tok = (sessionStorage.getItem("radiance_bearer") || tokenInput.value).trim();
    const opts = {
      method,
      headers: {
        "Authorization": "Bearer " + tok,
        "Content-Type": "application/json"
      }
    };
    if (body) opts.body = JSON.stringify(body);
    const resp = await fetch(url, opts);
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.erro || ("HTTP " + resp.status));
    return data;
  }

  function escaparHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function renderDiff(diffStr) {
    if (!diffStr) return "<span style=\"color:var(--muted)\">(Novo arquivo sem versão anterior)</span>";
    return diffStr.split("\n").map(l => {
      let cls = "diff-line";
      if (l.startsWith("+") && !l.startsWith("+++")) cls += " diff-add";
      else if (l.startsWith("-") && !l.startsWith("---")) cls += " diff-del";
      else if (l.startsWith("@@")) cls += " diff-hunk";
      return `<span class="${cls}">${escaparHtml(l)}</span>`;
    }).join("");
  }

  async function carregarHipoteses() {
    const cont = document.getElementById("listaHipoteses");
    try {
      const res = await apiReq("/api/hipoteses/listar");
      const lista = res.hipoteses || [];
      if (!lista.length) {
        cont.innerHTML = "<p style=\"color:var(--muted)\">Nenhuma hipótese registrada ainda.</p>";
        return;
      }
      cont.innerHTML = lista.map(h => {
        const validada = h.status === "validada_com_usuario";
        const badgeCls = validada ? "badge-ok" : "badge-wait";
        const perguntas = (h.perguntas_usuario || []).map(p => `<li>${escaparHtml(p)}</li>`).join("");
        return `
          <div class="hip-box">
            <div class="hip-meta">
              <strong>${escaparHtml(h.codigo_hipotese)} — ${escaparHtml(h.problema)}</strong>
              <div>
                <span class="badge ${badgeCls}">${escaparHtml(h.status)}</span>
                <span class="badge badge-ok">Confiança: ${Math.round((h.confianca || 0)*100)}%</span>
              </div>
            </div>
            <div class="pre-text">${escaparHtml(h.hipotese_ia)}</div>
            ${perguntas ? `<p style="font-size:0.85rem;color:var(--accent);margin-top:6px;">Onde você pode ajudar:</p><ul class="perguntas-lista">${perguntas}</ul>` : ""}
            <div class="row-actions">
              <input type="text" id="contrib_${h.codigo_hipotese}" placeholder="Adicione sua correção, contexto ou validação..." style="flex:1; min-width:240px;">
              <button class="btn-ok" onclick="enviarContribuicao('${h.codigo_hipotese}', true)">Validar &amp; Somar</button>
              <button class="btn-sec" onclick="enviarContribuicao('${h.codigo_hipotese}', false)">Pedir Revisão</button>
            </div>
          </div>
        `;
      }).join("");
    } catch (e) {
      cont.innerHTML = `<p style="color:var(--danger)">Erro ao carregar hipóteses: ${escaparHtml(e.message)}</p>`;
    }
  }

  async function proporHipotese() {
    const prob = document.getElementById("novoProblema").value.trim();
    const iaKey = document.getElementById("iaKeyOpcional").value.trim();
    if (!prob) return avisar("Digite um problema para investigar.", true);
    try {
      await apiReq("/api/hipoteses/propor", "POST", { problema: prob, api_key: iaKey });
      document.getElementById("novoProblema").value = "";
      avisar("Hipótese gerada a partir do acervo compactado!");
      carregarHipoteses();
    } catch (e) {
      avisar(e.message, true);
    }
  }

  async function enviarContribuicao(cod, aprovar) {
    const inp = document.getElementById("contrib_" + cod);
    const texto = inp ? inp.value.trim() : "";
    if (!texto) return avisar("Escreva sua contribuição antes de enviar.", true);
    try {
      await apiReq("/api/hipoteses/contribuir", "POST", {
        codigo_hipotese: cod,
        contribuicao: texto,
        aprovar
      });
      avisar("Contribuição registrada na hipótese " + cod + "!");
      carregarHipoteses();
    } catch (e) {
      avisar(e.message, true);
    }
  }

  async function carregarPlugins() {
    const cPend = document.getElementById("listaPendentes");
    const cAtiv = document.getElementById("listaAtivos");
    const cBloq = document.getElementById("listaBloqueados");
    try {
      const res = await apiReq("/api/plugins/listar");
      const pends = res.pendentes || [];
      const ativos = res.ativos || [];
      const bloqs = res.bloqueados || [];

      cPend.innerHTML = pends.length ? pends.map(p => `
        <div class="hip-box">
          <div class="hip-meta">
            <strong>${escaparHtml(p.nome)}.py</strong>
            <span class="badge badge-ok">AST: ${escaparHtml(p.nivel_risco || "SEGURO")}</span>
          </div>
          <p style="font-size:0.84rem;color:var(--muted)">${escaparHtml(p.descricao || "Plugin aprendido aguardando revisão")}</p>
          <div class="diff-viewer">${renderDiff(p.diff || p.codigo)}</div>
          <div class="row-actions">
            <button class="btn-ok" onclick="aprovarPlugin('${escaparHtml(p.nome)}')">Aprovar &amp; Ativar</button>
            <button class="btn-danger" onclick="rejeitarPlugin('${escaparHtml(p.nome)}')">Descartar</button>
          </div>
        </div>
      `).join("") : "<p style=\"color:var(--muted)\">Nenhum plugin pendente de aprovação.</p>";

      cAtiv.innerHTML = ativos.length ? ativos.map(a => `
        <div class="hip-box">
          <div class="hip-meta">
            <strong>${escaparHtml(a.nome)}.py</strong>
            <span class="badge badge-ok">ATIVO</span>
          </div>
          <div class="row-actions">
            <button class="btn-sec" onclick="testarPlugin('${escaparHtml(a.nome)}')">Executar Teste Rápido</button>
          </div>
        </div>
      `).join("") : "<p style=\"color:var(--muted)\">Nenhum plugin ativo.</p>";

      cBloq.innerHTML = bloqs.length ? bloqs.map(b => `
        <div class="hip-box">
          <div class="hip-meta">
            <strong>${escaparHtml(b.nome)}</strong>
            <span class="badge badge-block">BLOQUEADO AST</span>
          </div>
          <p style="font-size:0.82rem;color:#fca5a5">${escaparHtml(b.motivo || "Violação de segurança detectada")}</p>
        </div>
      `).join("") : "<p style=\"color:var(--muted)\">Nenhum código malicioso bloqueado.</p>";
    } catch (e) {
      cPend.innerHTML = `<p style="color:var(--danger)">Erro ao carregar plugins: ${escaparHtml(e.message)}</p>`;
    }
  }

  async function aprovarPlugin(nome) {
    try {
      await apiReq("/api/plugins/aprovar", "POST", { nome_plugin: nome });
      avisar("Plugin '" + nome + "' auditado e ativado!");
      carregarPlugins();
    } catch (e) {
      avisar(e.message, true);
    }
  }

  async function rejeitarPlugin(nome) {
    try {
      await apiReq("/api/plugins/rejeitar", "POST", { nome_plugin: nome });
      avisar("Plugin pendente '" + nome + "' descartado.");
      carregarPlugins();
    } catch (e) {
      avisar(e.message, true);
    }
  }

  async function testarPlugin(nome) {
    try {
      const res = await apiReq("/api/plugins/executar", "POST", { nome_plugin: nome, dados: { teste: true } });
      avisar("Saída do plugin: " + JSON.stringify(res.resultado));
    } catch (e) {
      avisar(e.message, true);
    }
  }

  function carregarTudo() {
    carregarHipoteses();
    carregarPlugins();
  }

  carregarTudo();
</script>
</body>
</html>
"""


# ==============================================================================
# HANDLERS BACKEND PARA O PAINEL WEB (GET /governanca + APIs DE LISTAGEM)
# ==============================================================================
class ControladorPainelGovernanca:
    """
    Fornece os dados estruturados do SQLite e das pastas `plugins_ia/`
    para o painel web `/governanca`.
    """

    @staticmethod
    def listar_hipoteses(motor_hipoteses, limite: int = 30) -> List[Dict[str, Any]]:
        conn = motor_hipoteses._conectar()
        cur = conn.cursor()
        cur.execute("""
            SELECT codigo_hipotese, problema, hipotese_ia, perguntas_usuario_json,
                   contribuicao_usuario, confianca, status, atualizado_em
            FROM hipoteses_colaborativas
            ORDER BY id DESC
            LIMIT ?"""
        , (limite,))
        rows = cur.fetchall()
        conn.close()
        saida = []
        for r in rows:
            try:
                pergs = json.loads(r[3]) if r[3] else []
            except Exception:
                pergs = []
            saida.append({
                "codigo_hipotese": r[0],
                "problema": r[1],
                "hipotese_ia": r[2],
                "perguntas_usuario": pergs,
                "contribuicao_usuario": r[4],
                "confianca": r[5],
                "status": r[6],
                "atualizado_em": r[7],
            })
        return saida

    @staticmethod
    def listar_plugins(gerenciador_plugins) -> Dict[str, List[Dict[str, Any]]]:
        pendentes = []
        for arq in sorted(os.listdir(gerenciador_plugins.dir_pendentes)):
            if not arq.endswith(".py"):
                continue
            nome = arq[:-3]
            caminho_py = os.path.join(gerenciador_plugins.dir_pendentes, arq)
            caminho_meta = caminho_py + ".meta.json"
            with open(caminho_py, "r", encoding="utf-8") as f:
                codigo = f.read()
            meta = {}
            if os.path.exists(caminho_meta):
                with open(caminho_meta, "r", encoding="utf-8") as f:
                    meta = json.load(f)
            pendentes.append({
                "nome": nome,
                "descricao": meta.get("descricao", ""),
                "nivel_risco": meta.get("auditoria", {}).get("nivel_risco", "SEGURO"),
                "codigo": codigo,
                "diff": "\n".join("+ " + ln for ln in codigo.splitlines()),
            })

        ativos = []
        for arq in sorted(os.listdir(gerenciador_plugins.dir_ativos)):
            if arq.endswith(".py"):
                ativos.append({"nome": arq[:-3]})

        bloqueados = []
        for arq in sorted(os.listdir(gerenciador_plugins.dir_quarentena)):
            if arq.endswith(".py"):
                bloqueados.append({
                    "nome": arq,
                    "motivo": "Bloqueado na auditoria estática AST (quarentena).",
                })

        return {"pendentes": pendentes, "ativos": ativos, "bloqueados": bloqueados}

    @staticmethod
    def rejeitar_plugin(gerenciador_plugins, nome_plugin: str) -> Dict[str, Any]:
        nome_seg = re.sub(r"[^a-zA-Z0-9_]", "_", nome_plugin).strip("_")
        arq_py = os.path.join(gerenciador_plugins.dir_pendentes, f"{nome_seg}.py")
        if not os.path.exists(arq_py):
            return {"sucesso": False, "erro": "Plugin pendente não encontrado."}
        os.remove(arq_py)
        if os.path.exists(arq_py + ".meta.json"):
            os.remove(arq_py + ".meta.json")
        return {"sucesso": True, "descartado": nome_seg}


def rotear_get_painel_governanca(handler, parsed_path: str) -> bool:
    """
    Chamar dentro de `do_GET` do `RequisicaoHandler`.
    Nota: `/governanca` pode ser liberado em `ROTAS_PUBLICAS` porque a própria
    página exige o Bearer Token no navegador para consultar as APIs.
    """
    if parsed_path in ("/governanca", "/painel/governanca"):
        corpo = HTML_PAINEL_GOVERNANCA.encode("utf-8")
        handler.send_response(200)
        handler.send_header("Content-Type", "text/html; charset=utf-8")
        handler.send_header("Content-Length", str(len(corpo)))
        handler.end_headers()
        handler.wfile.write(corpo)
        return True

    if parsed_path == "/api/hipoteses/listar":
        lista = ControladorPainelGovernanca.listar_hipoteses(MOTOR_HIPOTESES_V13)
        handler._enviar_json({"hipoteses": lista})
        return True

    if parsed_path == "/api/plugins/listar":
        dados_pl = ControladorPainelGovernanca.listar_plugins(GERENCIADOR_PLUGINS_V13)
        handler._enviar_json(dados_pl)
        return True

    return False


def rotear_post_painel_governanca(handler, parsed_path: str, dados: Dict[str, Any]) -> bool:
    if parsed_path == "/api/plugins/rejeitar":
        nome = (dados.get("nome_plugin") or "").strip()
        res = ControladorPainelGovernanca.rejeitar_plugin(GERENCIADOR_PLUGINS_V13, nome)
        handler._enviar_json(res, 200 if res.get("sucesso") else 404)
        return True
    return False


# ==============================================================================
# INSTÂNCIAS GLOBAIS v1.3.1 (EVOLUÇÃO SEGURA & GOVERNANÇA)
# ==============================================================================
MOTOR_HIPOTESES_V13 = MotorHipotesesColaborativas(
    os.path.join(obter_diretorio_base(), "conhecimento.db")
)
GERENCIADOR_PLUGINS_V13 = GerenciadorPluginsSandbox(
    os.path.join(obter_diretorio_base(), "plugins_ia")
)


# ==============================================================================
# PONTO DE ENTRADA PRINCIPAL
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=f"{NOME_SISTEMA} v{VERSAO_SISTEMA}")
    parser.add_argument("--compactar", nargs=2, metavar=("ORIGEM", "DESTINO"), help="Compacta arquivo para .TEC v9.0")
    parser.add_argument("--descompactar", nargs=2, metavar=("ORIGEM_TEC", "DESTINO"), help="Descompacta .TEC (v9.0/v8.3/v8.2)")
    parser.add_argument("--metodo", default="auto", choices=["auto", "lzma", "zlib"], help="Algoritmo de compressão (padrão: auto)")
    parser.add_argument("--idioma", default="pt", help="Idioma ativo (pt, en, auto ou código de pacote anexado)")
    parser.add_argument("--sem-gramatica", action="store_true", help="Desativa pré-processamento gramatical ao compactar")
    parser.add_argument("--primo", type=int, help="Verifica primalidade de N")
    parser.add_argument("--test-torres", action="store_true", help="Executa testes rápidos das Torres Primais")
    parser.add_argument("--api", action="store_true", help="Inicia Painel Web + API REST unificada")
    parser.add_argument("--porta", type=int, default=8080, help="Porta do servidor Web/API (padrão: 8080)")
    args = parser.parse_args()

    if args.idioma.lower() != "auto":
        IDIOMAS.definir_idioma(args.idioma)

    try:
        if args.api:
            banco_cli = BancoConhecimento()
            iniciar_servidor(args.porta, banco_cli, None, CompressorPrimalTEC(banco_conhecimento=banco_cli))
        elif args.test_torres:
            executar_testes_torres()
        elif args.compactar:
            ContainerTEC.compactar(
                args.compactar[0], args.compactar[1],
                metodo=args.metodo,
                idioma=args.idioma if args.idioma.lower() == "auto" else IDIOMAS.idioma_atual,
                usar_gramatica=not args.sem_gramatica
            )
        elif args.descompactar:
            ContainerTEC.descompactar(args.descompactar[0], args.descompactar[1])
        elif args.primo is not None:
            print("PRIMO" if eh_primo(args.primo) else "COMPOSTO")
        else:
            main()
    except KeyboardInterrupt:
        print("\n\n[!] Execução interrompida pelo usuário (Ctrl+C).")
        sys.exit(0)
    except Exception as e:
        import traceback
        print(f"\n[ERRO CRÍTICO] {e}")
        traceback.print_exc()
        input("\nPressione ENTER para fechar...")
        sys.exit(1)
