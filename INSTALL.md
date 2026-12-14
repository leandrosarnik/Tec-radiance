# 🔧 Guia de Instalação — Tec Radiance v1.3.1

---

## 1. Requisitos

### Obrigatórios
- **Python 3.8 ou superior** (testado em 3.8, 3.9, 3.10, 3.11, 3.12)
- **Sistema operacional:** Windows, Linux ou macOS
- **Espaço em disco:** ~5 MB (código) + espaço para banco de dados

### Opcionais
- **Conexão com internet** — para APIs acadêmicas (CrossRef, arXiv, OpenAlex) e IA (OpenAI).
- **Chave API OpenAI** — apenas se quiser usar compressão de conhecimento via IA.
- **Navegador web** — para acessar o painel em http://127.0.0.1:8080.

### Dependências Externas
**NENHUMA.** O Tec Radiance utiliza exclusivamente a biblioteca padrão do Python:
```
sqlite3, json, hashlib, zlib, lzma, struct, math, re, os, sys, time,
ast, difflib, argparse, urllib, multiprocessing, http.server,
importlib, secrets, functools, random, shutil, datetime, typing
```

---

## 2. Instalação

### Método 1: Download Direto (Recomendado)

```bash
# Baixe o arquivo principal
wget https://zenodo.org/records/XXXXXXX/files/tec_radiance.py
# ou acesse: https://doi.org/10.5281/zenodo.XXXXXXX

# Execute
python tec_radiance.py
```

### Método 2: Clonar Repositório

```bash
git clone https://github.com/SEU_USUARIO/tec-radiance.git
cd tec-radiance
python tec_radiance.py
```

### Método 3: Zenodo (Arquivo Único)

1. Acesse https://doi.org/10.5281/zenodo.XXXXXXX
2. Baixe `tec_radiance.py`
3. Execute com `python tec_radiance.py`

---

## 3. Verificando a Instalação

```bash
python tec_radiance.py --test-torres
```

Saída esperada:
```
==============================================================================
 TESTE — TORRES DE POTENCIAÇÃO PRIMAL
==============================================================================
[TESTE 1] Tetração 3^(5^7) mod 4294967291
  Carmichael: ...
  Euler:      ...
...
  Todos os testes concluídos.
==============================================================================
```

---

## 4. Configuração Opcional

### API Key OpenAI (para compressão de conhecimento)

Não é obrigatória. Sem ela, o sistema opera em **modo offline ancorado** no banco local.

Para usar a IA:
1. Obtenha uma chave em https://platform.openai.com/api-keys
2. Cole quando o sistema solicitar (opções 3, 4, 11, 13).
3. A chave **não é salva em disco** — é mantida apenas em memória na sessão.

### Diretório de Trabalho

O sistema cria automaticamente no diretório do script:
```
compressor_primal/livros/   # Livros .TEC v8.2
idiomas/                    # Pacotes de idioma
backups_radiante/           # Backups do editor
registro_experimental/      # Diário de bordo
plugins_ia/                 # Plugins aprendidos
conhecimento.db             # Banco SQLite principal
tecelao_conhecimento.db     # Banco FTS5
cache_conhecimento.json     # Cache de conhecimento
```

---

## 5. Executando

### Menu Interativo
```bash
python tec_radiance.py
```

### Painel Web
```bash
python tec_radiance.py --api --porta 8080
```

### Compressão Rápida (CLI)
```bash
python tec_radiance.py --compactar arquivo.txt arquivo.tec
python tec_radiance.py --descompactar arquivo.tec saida.txt
```

### Teste de Primalidade
```bash
python tec_radiance.py --primo 100000007927
```

---

## 6. Solução de Problemas

### "ModuleNotFoundError"
O sistema usa apenas bibliotecas padrão. Se aparecer este erro, sua instalação do Python está incompleta. Reinstale o Python com todos os módulos padrão.

### "PermissionError" ao criar arquivos
Execute em um diretório com permissão de escrita ou como administrador.

### APIs acadêmicas não respondem
Verifique conexão com internet. O sistema funciona normalmente sem elas (modo offline).

### "API Key obrigatória"
Algumas funções (opções 11, 13) exigem chave OpenAI. Use o modo offline (opção 4 sem chave) ou forneça a chave.

### Porta 8080 em uso
Use outra porta: `python tec_radiance.py --api --porta 9000`

---

## 7. Desinstalando

Remova o diretório do projeto:
```bash
rm -rf tec-radiance/
```

Os bancos SQLite e arquivos .TEC podem ser mantidos como backup.

---

## 8. Suporte

- **Documentação:** veja `README.md` e `docs/`
- **Issues:** https://github.com/SEU_USUARIO/tec-radiance/issues
- **DOI:** https://doi.org/10.5281/zenodo.XXXXXXX