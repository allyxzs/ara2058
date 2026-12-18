<p align="center"><img src="assets/demo.gif" alt="ARA 2058 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2058 logo" width="120"></p>

# ARA 2058 — Laboratório de Futuros de Adaptação Climática

**Caminhos de adaptação se abrindo em leque: escolha o ramo antes da enchente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2058/actions/workflows/ci.yml/badge.svg)

## O que faz

Classifica medidas de adaptação climática por redução de risco, cobenefícios e custo, abrindo opções de cidade e campo em ordem de prioridade para planejar cenários.

- Dark premium dashboard with its own visual metaphor (fan), accent #c084fc
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 2058](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara2058 demo
./bin/ara2058 plan exemplo/items.json
./bin/ara2058 grafico assets/grafico.svg
./bin/ara2058 serve   # http://127.0.0.1:20580
make check
```

## Demo determinística

```text
ARA 2058 — Laboratório de Futuros de Adaptação Climática (demo, 2026-12-18)
- Wetland buffer          82.0  high
- Drought crops           77.4  high
- Early warning           76.1  high
- Shade corridors         72.7  moderate
- Cool roofs              65.3  moderate
- Flood gates             54.2  watch
average 71.3 · top Wetland buffer · 6 items
```

## Exemplo de entrada

See [`exemplo/items.json`](exemplo/items.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Cada item tem nome e três campos numéricos: `risk_reduction` (Redução de risco (0-100)), `co_benefit` (Cobenefícios (0-100)), `cost_m` (Custo (milhões)).

## API local

| Method | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2058","porta":20580}` (verificação de saúde) |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/plan` | analisa itens e devolve o resumo classificado `{"items":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Prioridade aqui não é ciência do clima: riscos locais, engenharia e planos oficiais de adaptação decidem. Este laboratório organiza opções; não certifica segurança. Decisões ambientais exigem profissionais qualificados e órgãos oficiais.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
