# -*- coding: utf-8 -*-
# =============================================================================
# TCC — Violência política de gênero contra Talíria Petrone no X
# ETAPA 1 — Junção, deduplicação, filtragem e pseudonimização (corpus de março/2026)
#
# Como usar no Colab: cada bloco "# %%" é uma célula. Copie célula por célula,
# na ordem, e rode. Nenhuma célula imprime nomes de usuário reais.
# =============================================================================

# %% [1] Parâmetros e montagem do Google Drive -------------------------------
from google.colab import drive
drive.mount('/content/drive')

from pathlib import Path

# Pasta onde estão os .ndjson exportados pelo Zeeschuimer (ajuste se preciso)
PASTA_NDJSON = Path('/content/drive/MyDrive/TCC/dados_brutos/marco_2026')

# Pasta de saída (dados de trabalho, pseudonimizados)
PASTA_SAIDA = Path('/content/drive/MyDrive/TCC/dados_processados/marco_2026')

# Pasta RESTRITA: tabela de códigos dos usuários. Nunca compartilhar/publicar.
PASTA_RESTRITA = Path('/content/drive/MyDrive/TCC/restrito')

# Perfil da parlamentar (minúsculas, sem @). Perfis desta lista NÃO são
# pseudonimizados no texto, por se tratar de pessoa pública objeto da pesquisa.
PERFIL_ALVO = 'taliriapetrone'
PERFIS_PUBLICOS = {PERFIL_ALVO}

# Recorte temporal das postagens-mãe (horário de Brasília)
INICIO = '2026-03-01'
FIM = '2026-03-31 23:59:59'
FUSO = 'America/Sao_Paulo'

# Trocar links por um marcador no texto que vai para o classificador?
SUBSTITUIR_URLS = True

for p in (PASTA_SAIDA, PASTA_RESTRITA):
    p.mkdir(parents=True, exist_ok=True)


# %% [2] Leitura de todos os .ndjson -----------------------------------------
# O Zeeschuimer grava um objeto JSON por linha. Cada linha traz metadados da
# captura (timestamp_collected, source_url...) e, em "data", o tweet tal como o
# X o entregou ao navegador.
import json

registros, linhas_invalidas = [], 0
arquivos = sorted(PASTA_NDJSON.glob('*.ndjson'))
print(f'{len(arquivos)} arquivo(s) encontrado(s).')

for arq in arquivos:
    with open(arq, encoding='utf-8') as f:
        for n_linha, linha in enumerate(f, start=1):
            linha = linha.strip()
            if not linha:
                continue
            try:
                obj = json.loads(linha)
            except json.JSONDecodeError:
                linhas_invalidas += 1
                continue
            obj['_arquivo'] = arq.name      # de qual exportação veio
            registros.append(obj)

print(f'Linhas lidas: {len(registros)} | linhas inválidas: {linhas_invalidas}')


# %% [3] Extração dos campos de interesse ------------------------------------
# A estrutura do X muda com frequência; por isso a função tenta mais de um
# caminho para cada campo e devolve None quando não acha.
import pandas as pd

def _get(d, *caminho):
    """Navega com segurança por dicionários aninhados."""
    for chave in caminho:
        if not isinstance(d, dict):
            return None
        d = d.get(chave)
    return d

def extrair(obj):
    t = obj.get('data', {}) or {}
    # Tweets com restrição de visibilidade vêm "embrulhados" em t['tweet']
    if t.get('__typename') == 'TweetWithVisibilityResults' or ('tweet' in t and 'legacy' not in t):
        t = t.get('tweet', t)
    leg = t.get('legacy', {}) or {}
    autor = _get(t, 'core', 'user_results', 'result') or {}

    # Texto: tweets longos ficam em note_tweet; os demais em legacy.full_text
    texto = _get(t, 'note_tweet', 'note_tweet_results', 'result', 'text') or leg.get('full_text')

    # Mídias (fotos, GIFs, vídeos)
    midias = _get(leg, 'extended_entities', 'media') or _get(leg, 'entities', 'media') or []
    fotos = [m.get('media_url_https') for m in midias if m.get('type') == 'photo']

    # Menções com id (usado para pseudonimizar menções de forma consistente)
    mencoes = {
        (m.get('screen_name') or '').lower(): m.get('id_str')
        for m in (_get(leg, 'entities', 'user_mentions') or [])
    }

    return {
        'tweet_id': t.get('rest_id') or leg.get('id_str') or obj.get('item_id'),
        'conversa_id': leg.get('conversation_id_str'),
        'resposta_a_tweet_id': leg.get('in_reply_to_status_id_str'),
        'resposta_a_usuario_id': leg.get('in_reply_to_user_id_str'),
        'citacao': bool(leg.get('is_quote_status')),
        'autor_id': autor.get('rest_id') or leg.get('user_id_str'),
        'autor_handle': (_get(autor, 'core', 'screen_name') or _get(autor, 'legacy', 'screen_name') or '').lower(),
        'criado_em': leg.get('created_at'),
        'coletado_em': obj.get('timestamp_collected'),
        'texto': texto,
        'idioma': leg.get('lang'),
        'curtidas': leg.get('favorite_count'),
        'respostas': leg.get('reply_count'),
        'reposts': leg.get('retweet_count'),
        'citacoes': leg.get('quote_count'),
        'n_midias': len(midias),
        'tipos_midia': ','.join(sorted({m.get('type', '') for m in midias})) or None,
        'urls_fotos': fotos,
        '_mencoes': mencoes,
        'url_origem_captura': obj.get('source_url'),
        'arquivo_origem': obj.get('_arquivo'),
    }

df = pd.DataFrame([extrair(o) for o in registros])

# Datas: o X usa "Sun Mar 01 12:00:00 +0000 2026"; o Zeeschuimer usa epoch em ms
df['criado_em'] = pd.to_datetime(df['criado_em'], format='%a %b %d %H:%M:%S %z %Y',
                                 errors='coerce').dt.tz_convert(FUSO)
df['coletado_em'] = pd.to_datetime(df['coletado_em'], unit='ms', utc=True,
                                   errors='coerce').dt.tz_convert(FUSO)

sem_id = df['tweet_id'].isna().sum()
sem_texto = df['texto'].isna().sum()
print(f'Itens extraídos: {len(df)} | sem id: {sem_id} | sem texto: {sem_texto}')
df = df.dropna(subset=['tweet_id', 'texto'])


# %% [4] Deduplicação --------------------------------------------------------
# O mesmo tweet é capturado várias vezes ao rolar a página ou recarregar.
# Mantemos a captura MAIS ANTIGA (mais próxima da publicação) e guardamos
# quantas vezes ele apareceu.
n_antes = len(df)
df = df.sort_values('coletado_em')
df['n_capturas'] = df.groupby('tweet_id')['tweet_id'].transform('size')
df = df.drop_duplicates(subset='tweet_id', keep='first').reset_index(drop=True)
print(f'Deduplicação por tweet_id: {n_antes} -> {len(df)} ({n_antes - len(df)} duplicatas)')

# Textos idênticos de tweets DIFERENTES não são removidos: podem indicar
# ataques coordenados (copia-e-cola), o que é dado analítico. Apenas sinalizamos.
df['texto_repetido'] = df.duplicated(subset='texto', keep=False)
print(f'Tweets distintos com texto idêntico a outro: {df["texto_repetido"].sum()}')


# %% [5] Separar postagens-mãe, respostas da Talíria e comentários -----------
# Identifica o id numérico da parlamentar (mais estável que o @, que pode mudar)
ids_alvo = set(df.loc[df['autor_handle'] == PERFIL_ALVO, 'autor_id'].dropna())
eh_alvo = df['autor_id'].isin(ids_alvo) | (df['autor_handle'] == PERFIL_ALVO)

# Postagens-mãe: tweets da Talíria que iniciam conversa, dentro do recorte
inicio = pd.Timestamp(INICIO, tz=FUSO)
fim = pd.Timestamp(FIM, tz=FUSO)
posts_mae = df[eh_alvo & (df['tweet_id'] == df['conversa_id'])
               & df['criado_em'].between(inicio, fim)].copy()
ids_posts_mae = set(posts_mae['tweet_id'])

# Respostas da própria Talíria dentro das conversas (removidas do corpus,
# mas contadas para o relatório)
respostas_alvo = df[eh_alvo & (df['tweet_id'] != df['conversa_id'])]

# Comentários de terceiros: pertencem a uma conversa iniciada por um post-mãe
# de março. Se o post-mãe não foi capturado, aceitamos respostas diretas à
# Talíria publicadas em março (marcadas para conferência).
na_conversa = df['conversa_id'].isin(ids_posts_mae)
resposta_direta_sem_mae = (df['resposta_a_usuario_id'].isin(ids_alvo)
                           & ~na_conversa
                           & df['criado_em'].between(inicio, fim))

comentarios = df[~eh_alvo & (na_conversa | resposta_direta_sem_mae)].copy()
comentarios['post_mae_capturado'] = comentarios['conversa_id'].isin(ids_posts_mae)
# Resposta direta ao post-mãe (1º nível) ou resposta a outro comentário (fio)
comentarios['nivel'] = comentarios.apply(
    lambda r: 'direta' if r['resposta_a_tweet_id'] == r['conversa_id'] else 'fio', axis=1)

fora_do_recorte = len(df) - len(posts_mae) - len(respostas_alvo) - len(comentarios)
print(f'Postagens-mãe de março: {len(posts_mae)}')
print(f'Respostas da própria Talíria removidas: {len(respostas_alvo)}')
print(f'Comentários de terceiros: {len(comentarios)} '
      f'(sem post-mãe capturado: {(~comentarios["post_mae_capturado"]).sum()})')
print(f'Itens fora do recorte (outras conversas, outras datas, etc.): {fora_do_recorte}')


# %% [6] Chave de pseudonimização --------------------------------------------
# Usamos HMAC-SHA256 com um "sal" secreto: o mesmo usuário sempre recebe o
# mesmo código, mas sem o sal é inviável reverter. O sal fica nos Secrets do
# Colab (ícone de chave na barra lateral), NUNCA no notebook.
#
# Para criar o sal (uma única vez), rode em uma célula descartável:
#     import secrets; print(secrets.token_hex(32))
# copie o valor para um Secret chamado SAL_PSEUDONIMIZACAO e APAGUE a célula.
# Use o MESMO sal do corpus de jan–fev, se já existir, para manter os códigos.
import hmac, hashlib
from google.colab import userdata

SAL = userdata.get('SAL_PSEUDONIMIZACAO').encode()

def hash_usuario(chave):
    """chave = id numérico do usuário (preferível) ou @ em minúsculas."""
    return hmac.new(SAL, str(chave).encode(), hashlib.sha256).hexdigest()

# Tabela hash -> usuario_0001. Ela NÃO contém @ nem ids reais: sozinha não
# reidentifica ninguém. Se já existir (corpus anterior), continuamos a numeração.
ARQ_TABELA = PASTA_RESTRITA / 'tabela_codigos_usuarios.csv'
if ARQ_TABELA.exists():
    tabela = pd.read_csv(ARQ_TABELA, dtype=str)
    codigos = dict(zip(tabela['hash'], tabela['codigo']))
else:
    codigos = {}

def codigo_usuario(chave):
    h = hash_usuario(chave)
    if h not in codigos:
        codigos[h] = f'usuario_{len(codigos) + 1:04d}'
    return codigos[h]


# %% [7] Pseudonimizar autores e menções no texto ----------------------------
import re

# Dicionário @ -> id, montado a partir de todos os autores e menções capturados,
# para que "@fulano" no texto receba o mesmo código que fulano como autor.
handle_para_id = dict(zip(df['autor_handle'], df['autor_id']))
for m in df['_mencoes']:
    for h, i in m.items():
        if h and i:
            handle_para_id.setdefault(h, i)

RE_MENCAO = re.compile(r'@(\w{1,15})')
RE_URL = re.compile(r'https?://\S+')
RE_MENCOES_INICIAIS = re.compile(r'^(?:@\w{1,15}\s+)+')

def pseudonimizar_texto(texto):
    def troca(m):
        h = m.group(1).lower()
        if h in PERFIS_PUBLICOS:
            return m.group(0)
        return '@' + codigo_usuario(handle_para_id.get(h, h))
    return RE_MENCAO.sub(troca, texto)

def preparar_texto(texto):
    """Texto para o classificador: sem as menções automáticas do início da
    resposta (o X as insere sozinho), com links trocados por marcador."""
    t = RE_MENCOES_INICIAIS.sub('', texto)
    t = pseudonimizar_texto(t)
    if SUBSTITUIR_URLS:
        t = RE_URL.sub('[URL]', t)
    return re.sub(r'\s+', ' ', t).strip()

comentarios['usuario'] = [codigo_usuario(i if pd.notna(i) else h)
                          for i, h in zip(comentarios['autor_id'], comentarios['autor_handle'])]
comentarios['texto_pseudonimizado'] = comentarios['texto'].map(pseudonimizar_texto)
comentarios['texto_limpo'] = comentarios['texto'].map(preparar_texto)

# Comentários que ficaram vazios após a limpeza (só menções/links)
vazios = comentarios['texto_limpo'].str.len().eq(0) & comentarios['n_midias'].eq(0)
print(f'Comentários sem texto nem mídia após limpeza (removidos): {vazios.sum()}')
comentarios = comentarios[~vazios]

# Salva a tabela de códigos atualizada (pasta restrita)
pd.DataFrame({'hash': list(codigos), 'codigo': list(codigos.values())}).to_csv(ARQ_TABELA, index=False)
print(f'Usuários distintos com código: {len(codigos)}')


# %% [8] Intervalo entre publicação e coleta (para o registro da coleta) -------------
comentarios['intervalo_dias'] = (comentarios['coletado_em'] - comentarios['criado_em']).dt.total_seconds() / 86400
print(comentarios['intervalo_dias'].describe().round(1))


# %% [9] Separar comentários com imagem e salvar -----------------------------
# Colunas que saem do arquivo de trabalho: @, ids de autor e menções reais.
COLS_IDENTIFICADORAS = ['autor_id', 'autor_handle', 'resposta_a_usuario_id', '_mencoes', 'texto']
base = comentarios.drop(columns=COLS_IDENTIFICADORAS)
base['tem_imagem'] = base['urls_fotos'].map(len) > 0

com_imagem = base[base['tem_imagem']].copy()

base.drop(columns=['urls_fotos']).to_csv(PASTA_SAIDA / 'comentarios_marco_pseudonimizados.csv', index=False)
com_imagem.to_csv(PASTA_SAIDA / 'comentarios_marco_com_imagem.csv', index=False)
posts_mae.drop(columns=['_mencoes']).to_csv(PASTA_SAIDA / 'posts_mae_marco.csv', index=False)

print(f'Comentários salvos: {len(base)} | com imagem (para o BLIP): {len(com_imagem)}')

# OBSERVAÇÃO: os tweet_id continuam no arquivo de trabalho porque são
# necessários para rastrear a fonte. Eles permitem chegar ao perfil pelo X;
# por isso esses CSVs NÃO serão publicados — só métricas e o código.


# %% [10] (Opcional) Baixar as imagens para o BLIP ---------------------------
# As imagens podem conter rostos e dados pessoais: salve apenas na pasta
# restrita. Os links do X podem expirar, então baixe logo após a limpeza.
import requests, time

PASTA_IMAGENS = PASTA_RESTRITA / 'imagens_marco'
PASTA_IMAGENS.mkdir(exist_ok=True)
falhas = 0
for _, r in com_imagem.iterrows():
    for k, url in enumerate(r['urls_fotos']):
        destino = PASTA_IMAGENS / f"{r['tweet_id']}_{k}.jpg"
        if destino.exists():
            continue
        try:
            resp = requests.get(url + '?name=large', timeout=20)
            resp.raise_for_status()
            destino.write_bytes(resp.content)
        except Exception:
            falhas += 1
        time.sleep(0.5)   # pausa para não sobrecarregar o servidor
print(f'Imagens baixadas; falhas: {falhas}')


# %% [11] Relatório da etapa (números para o registro da coleta) ---------------
relatorio = {
    'arquivos_ndjson': len(arquivos),
    'linhas_lidas': len(registros),
    'linhas_invalidas': linhas_invalidas,
    'itens_unicos': int(n_antes - (n_antes - len(df))),
    'duplicatas_removidas': int(n_antes - len(df)),
    'posts_mae_marco': len(posts_mae),
    'respostas_taliria_removidas': len(respostas_alvo),
    'comentarios_finais': len(base),
    'comentarios_com_imagem': len(com_imagem),
    'comentarios_sem_post_mae_capturado': int((~base['post_mae_capturado']).sum()),
    'comentarios_texto_repetido': int(base['texto_repetido'].sum()),
    'usuarios_distintos': int(base['usuario'].nunique()),
    'intervalo_publicacao_coleta_dias_mediana': round(float(base['intervalo_dias'].median()), 1),
    'intervalo_publicacao_coleta_dias_min': round(float(base['intervalo_dias'].min()), 1),
    'intervalo_publicacao_coleta_dias_max': round(float(base['intervalo_dias'].max()), 1),
    'comentarios_por_post_mae': base.groupby('conversa_id').size().describe().round(1).to_dict(),
}
with open(PASTA_SAIDA / 'relatorio_etapa1.json', 'w', encoding='utf-8') as f:
    json.dump(relatorio, f, ensure_ascii=False, indent=2)
relatorio
