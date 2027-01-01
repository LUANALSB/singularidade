# Singularidade

<p align="center"><img src="banner.webp?v=2" alt="Singularidade" width="100%"></p>

Skill de autoaperfeiçoamento recursivo controlado (*Human-in-the-Loop*) para agentes compatíveis com o padrão Agent Skills.

## Conteúdo

```text
singularidade/
├── SKILL.md
├── CHANGELOG.md
├── README.md
├── banner.webp
├── icone.webp
├── propostas.json
├── scripts/
│   └── verificar.py
├── templates/
│   ├── EVOLUTION_PROPOSAL.md
│   └── CHANGELOG_ENTRY.md
└── tests/
    ├── CASOS.md
    └── test_skill.py
```

## Instalação

1. Copie a pasta `singularidade/` para o diretório de skills reconhecido pelo seu agente, mantendo o nome da pasta igual ao campo `name` do frontmatter.
2. Recarregue ou reindexe as skills conforme o procedimento do agente hospedeiro.
3. Teste a descoberta e a execução usando `/singularidade` ou uma correção simulada.

O caminho exato de instalação depende do produto hospedeiro. A skill não instala a si própria, não altera o prompt de sistema e não cria permissões ou comandos slash automaticamente. O agente hospedeiro precisa suportar Agent Skills e encaminhar os gatilhos manuais, reativos e proativos.

## Teste local

Requer Python 3.10 ou superior. Na raiz da pasta:

```bash
python -m unittest discover -s tests -v
```

Os testes verificam a estrutura e a presença dos controles essenciais. Eles não substituem testes de integração no agente hospedeiro.

## Como funciona

1. **Audita** falhas e acertos com evidência observável, no tamanho proporcional ao impacto (micro, padrão ou completa).
2. **Propõe** melhorias em três níveis (v1 tática, v2 sistêmica, v3 exponencial), com poda de redundâncias.
3. **Só muda com aprovação** explícita do usuário, em diff antes/depois.
4. **Mede o resultado**: toda evolução nasce com métrica, prazo de medição e condição de encerrar/reverter, registrada em `propostas.json` com placar (aplicadas × medidas × funcionaram). `scripts/verificar.py` aponta propostas expiradas e medições vencidas.

## Contrato de segurança

A skill propõe mudanças. Ela só registra uma evolução permanente após aprovação explícita (`Aprovar v1`, `Aprovar v2` ou `Aprovar v3`) e somente se o ambiente oferecer um mecanismo autorizado de escrita. Nenhuma aprovação permite alterar guardrails, políticas ou permissões de maior prioridade.
