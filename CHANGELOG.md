# Changelog — Singularidade

Todas as datas seguem `AAAA-MM-DD`. Este arquivo registra a linha de base e as evoluções permanentes efetivamente aprovadas e aplicadas.

## [1.0.0] — 2027-01-01

- **Tipo:** baseline inicial solicitada pelo usuário.
- **ID:** `SG-BASELINE-2027-01-01`.
- **Motivo:** estabelecer um protocolo controlado de auditoria, destilação de padrões, propostas em três níveis, poda de redundâncias e aprovação humana.
- **Impacto esperado:** tornar melhorias operacionais explícitas, testáveis e versionadas, sem autoalteração não autorizada nem mudança de guardrails.
- **Nota:** esta entrada registra a criação inicial do pacote solicitado; não representa uma evolução autônoma aprovada pelo loop em execução.

<!-- Novas evoluções aprovadas devem ser acrescentadas abaixo, da mais recente para a mais antiga. -->

## [1.1.0] — 2027-01-01

- **ID:** `SG-2027-01-01-01`.
- **Nível aprovado:** v1+v2+v3 (usuário aprovou todos os pacotes do mapa completo de melhorias; a ressalva contra automação prematura ficou registrada).
- **Motivo:** auditoria da v1.0.0 — prova fraca de resultado, ritual pesado pra correção simples, testes só estruturais, propostas sem registro nem medição.
- **Mudança aplicada:** auditoria micro/padrão/completa sem travar conserto imediato; causa fato/hipótese (v2 exige 2+ ocorrências, v3 exige custo manual medido); teto de 400 linhas com poda; lote e expiração de 14 dias; registro `propostas.json` com placar; métrica/prazo/condição de encerrar obrigatórios; casos de comportamento em `tests/CASOS.md`; integração com ferramentas e economia de contexto; automação `scripts/verificar.py` com cobrança semanal.
- **Impacto esperado:** menos burocracia em erro bobo, nenhuma regra permanente sem medição.
- **Métrica e prazo de medição:** até 2027-01-15, toda proposta nova com métrica+prazo no registro, nenhuma correção simples com protocolo completo, verificador semanal sem erro.
- **Condição de encerrar/reverter:** se em 14 dias o registro não for usado ou o ritual continuar pesado, propor reversão do v3 e simplificação.
- **Resultado medido (preencher no prazo):** pendente.


