# 🏗️ Arquitetura — Tec Radiance v1.3.1

Documento técnico da arquitetura unificada do sistema.

---

## 1. Visão Geral em Camadas

```
┌─────────────────────────────────────────────────────────────────┐
│                    INTERFACE (CLI + Web)                         │
│  Menu Principal (33 opções) │ Painel Web │ API REST │ Governança│
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                  NÚCLEO DE ORQUESTRAÇÃO                          │
│  NucleoEvolucao │ EditorManual │ DiarioDeBordo │ CacheConhecim. │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                   SUBSISTEMAS ESPECIALIZADOS                     │
├──────────────┬──────────────┬──────────────┬────────────────────┤
│ Tecelão RAG  │ Sistema CEP  │ Container    │ Motor Primos       │
│ v3.0-RAG     │ (Compressor) │ .TEC v9.0    │ v7.2.0             │
├──────────────┼──────────────┼──────────────┼────────────────────┤
│ Genética     │ APIs         │ Idiomas &    │ Governança AST     │
│ Primal v8.4  │ Acadêmicas   │ Gramática    │ v1.3.1             │
└──────────────┴──────────────┴──────────────┴────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                    PERSISTÊNCIA (SQLite)                         │
│  regras │ referencias │ textos_fonte │ auditorias_geneticas     │
│  ngramas_semanticos │ hipoteses_colaborativas │ conhecimento    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Subsistemas Principais

### 2.1 Tecelão Radiante v3.0-RAG
Simulador de emergência cruzando regras estruturais com entropia de Pi e sementes de primos.

**Componentes:**
- `gerar_digitos_pi()` — Fórmula de Machin (4·arccot(5) − arccot(239)).
- `simular_cenario()` — Cálculo de tensão emergente.
- `TecelaoRadianteRAG` — Base FTS5 + N-Gramas + consenso OpenAlex.

**Fluxo:**
```
Pergunta → Extração de N-Gramas → Busca FTS5 + CEPs → Consenso OpenAlex → Prompt Ancorado → IA
```

### 2.2 Sistema CEP (Compressão de Conhecimento)
Extrai regras estruturais via IA e busca fontes acadêmicas para validação por consenso.

**Componentes:**
- `CompressorCEP` — Orquestrador de compressão + APIs.
- `APIsAcademicas` — CrossRef, arXiv, OpenAlex.
- `BancoConhecimento` — SQLite com 5 tabelas.

**Fluxo:**
```
Texto → IA (extração de regras) → CEP (hash 12 chars) → APIs acadêmicas → SQLite
```

### 2.3 Container .TEC v9.0
Formato binário proprietário com compressão universal em blocos.

**Camadas:**
```
[ Magic 6B ] [ Versão 1B ] [ Flags 4B ] [ Tam.Bloco 4B ] [ Qtd.Blocos 4B ]
[ Semente Torre 4B ] [ Tam.Original 8B ] [ Assinatura 8B ] [ SHA-256 32B ]
[ Blocos: [Tam 4B] + [Dados LZMA/ZLIB] ]...
```

**Diferenciais:**
- Torres de Potenciação Primal (tetração modular Carmichael/Euler).
- Pré-processamento gramatical opcional (PT/EN).
- Barra de progresso ao vivo.

Veja especificação completa em [`docs/tec_format_spec.md`](docs/tec_format_spec.md).

### 2.4 Motor Matemático de Primos v7.2.0

**Pipeline de primalidade:**
```
N → Filtro 510.510 → Lei 16 (quadrados) → Block GCD → Miller-Rabin base 2 → Lucas-Selfridge
```

**Pipeline de fatoração:**
```
N → Crivo pequenos → Bhaskara+Lei16 → Dupla Poda Piramidal → Pollard-Brent recursivo
```

Veja detalhes em [`docs/math_algorithms.md`](docs/math_algorithms.md).

### 2.5 Edição Genética Primal v8.4.0

**Operações:**
- `gerar_piramide_genetica()` — Decomposição binária até raiz 1.
- `comparar_piramides_lado_a_lado()` — Alinhamento com produtos horizontais e delta.
- `fatorar_bhaskara_lei16()` — Diferença de quadrados acelerada.
- `fatorar_dupla_poda()` — Bottom-up + Top-down com poda de prefixo.
- `auditar_genetica_rsa()` — Tronco ancestral + pureza Cunningham.
- `comprimir_par_tec()` — Codec eliminando prefixo binário compartilhado.

### 2.6 Governança AST v1.3.1

**Componentes:**
- `SanitizadorPromptRAG` — Detecção de prompt injection.
- `GuardiaoSegurancaCodigo` — Auditoria AST com whitelist/blacklist.
- `MotorHipotesesColaborativas` — Investigação + contribuição do usuário.
- `GerenciadorPluginsSandbox` — Fluxo pendente → aprovado → ativo.

**Fluxo de plugin:**
```
Código proposto → Guardião AST → plugins_ia/pendentes/ → Revisão humana → plugins_ia/ativos/
                                            ↓
                                  plugins_ia/quarentena_bloqueados/
```

---

## 3. Persistência

### Banco `conhecimento.db`
| Tabela | Função |
|---|---|
| `regras` | CEPs (regras estruturais) |
| `referencias` | Fontes acadêmicas cruzadas |
| `textos_fonte` | Textos originais |
| `auditorias_geneticas` | Auditorias RSA genéticas |
| `ngramas_semanticos` | Padrões linguísticos aprendidos |
| `hipoteses_colaborativas` | Hipóteses em investigação |

### Banco `tecelao_conhecimento.db`
- Tabela `conhecimento` + índice virtual FTS5 para busca full-text.

---

## 4. Servidor Web + API REST

**Stack:** `http.server` (stdlib) — sem frameworks externos.

**Rotas principais:**
- `GET /` — Painel web principal.
- `GET /governanca` — Painel de governança.
- `GET /api/health` — Status do sistema.
- `POST /api/cep/comprimir` — Comprimir conhecimento.
- `POST /api/tec/compactar` — Comprimir arquivo .TEC v9.0.
- `POST /api/rag/consultar` — Consulta RAG unificada.
- `POST /api/hipoteses/propor` — Propor nova hipótese.
- `POST /api/plugins/aprovar` — Aprovar plugin pendente.

Veja referência completa em [`docs/api_reference.md`](docs/api_reference.md).

---

## 5. Fluxo de Dados Típico

### Compressão .TEC v9.0
```
Arquivo origem
  → ContainerTEC.analisar_melhor_compressao()
  → Detecção UTF-8 + idioma
  → hook_indexar_na_compactacao() (FTS5 + N-Gramas)
  → Codificação gramatical (opcional)
  → Compressão LZMA/ZLIB em blocos
  → Cálculo SHA-256
  → MotorTorresPrimais.gerar_assinatura_cabecalho()
  → Escrita do container .TEC
```

### Consulta RAG Unificada
```
Pergunta
  → PreprocessadorLinguistico.extrair_assinatura_semantica()
  → TecelaoRadianteRAG.buscar_rag() (FTS5)
  → BancoConhecimento.buscar_regras_por_termos() (CEPs)
  → BancoConhecimento.buscar_ngramas_relacionados()
  → (Opcional) OpenAlex para consenso
  → Prompt ancorado → IA (ou modo offline)
```

---

## 6. Segurança

- **Auditoria AST obrigatória** em todo código colado/importado.
- **Funções obrigatórias preservadas** (lista em `EditorManual.FUNCOES_OBRIGATORIAS`).
- **Backup duplo** em toda atualização (ANTIGO + NOVO).
- **Sandbox** antes de aplicar qualquer mudança.
- **Bearer Token** no painel de governança.
- **Sanitização** contra prompt injection em documentos.

---

## 7. Extensibilidade

- **Idiomas:** anexar `idiomas/<codigo>.json` sem alterar código.
- **Plugins:** fluxos de proposta/aprovação/execução isolados.
- **Gramática:** aprendizado incremental de n-gramas em `idiomas/<cod>_gramatica.json`.
- **APIs acadêmicas:** novas fontes podem ser adicionadas em `APIsAcademicas`.