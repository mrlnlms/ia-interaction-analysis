"""Teste de paridade: ingest_cli.py incremental vs run_pipeline.py brute force.

Objetivo: dado o mesmo data/raw/, rodar ingest_cli 2x (incremental em dois batches)
deve produzir o mesmo data/unified/ que run_pipeline.py produziria (1x brute).

Status: skeleton. Implementar quando houver fixtures reusaveis de dados CLI sinteticos
em volume suficiente pra detectar divergencias sutis.

Validacao manual (ja feita em 2026-04-18):
- Rodar smoke test do ingest_cli.py
- Confirmar que totais de conversations/messages/events batem com o esperado
- Confirmar que curated/<4 parquets> nao sao tocados (mtime/size iguais)
- Confirmar que execucoes repetidas sao idempotentes (quando nao ha nova atividade)
"""

import pytest


@pytest.mark.slow
def test_incremental_matches_brute_force_for_cli():
    """TODO: implementar quando houver fixtures de dados CLI reusaveis.

    Estrategia:
      1. Gerar subset sintetico pequeno (5-10 sessoes por fonte CLI)
      2. Dividir em 2 batches
      3. Rodada A (brute force): pipeline com tudo de uma vez
      4. Rodada B (incremental): ingest com batch 1, depois batch 2
      5. Comparar DataFrames final pro final (conversations, messages, events)
    """
    pytest.skip("Aguardando fixtures de dados CLI sinteticos reusaveis")
