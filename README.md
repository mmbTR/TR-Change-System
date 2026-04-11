<p align="center">
  <img src="assets/img/banner-change-system.png" alt="TR Change System" width="100%">
</p>

# TR Change System

**Operating System de Transformação** — repositório interno da Thomson Reuters para escalar o modelo de atuação do Change Agent em qualquer vertical.

Playbooks, templates, rituais e artefatos acionáveis para que Change Agents repliquem transformação com clareza, diagnóstico e dados.

---

## Trilhas

<table>
<tr>
<td align="center" width="25%">
<img src="assets/img/trilha-playbook.png" width="120"><br>
<strong><a href="playbooks/change-agent.md">Playbook</a></strong><br>
<sub>Identidade, pilares, modelo de operação e outcomes do Change Agent</sub>
</td>
<td align="center" width="25%">
<img src="assets/img/trilha-diagnostico.png" width="120"><br>
<strong><a href="templates/diagnostico/">Diagnóstico</a></strong><br>
<sub>Canvas de avaliação estruturada em 6 blocos com semáforo</sub>
</td>
<td align="center" width="25%">
<img src="assets/img/trilha-delivery.png" width="120"><br>
<strong><a href="templates/delivery-follow-up/">Delivery Follow-up</a></strong><br>
<sub>Status executivo quinzenal com KPIs, riscos e enablers</sub>
</td>
<td align="center" width="25%">
<img src="assets/img/trilha-plano-acao.png" width="120"><br>
<strong><a href="templates/plano-de-acao/">Plano de Ação</a></strong><br>
<sub>Intervenção estruturada com ondas de execução</sub>
</td>
</tr>
</table>

---

## Quick Start

### 1. Playbook do Change Agent

Leia o [Playbook](playbooks/change-agent.md) para entender o papel, os pilares de atuação e o modelo de operação. Este é o ponto de partida para qualquer Change Agent.

### 2. Diagnóstico de Vertical

Ao iniciar atuação em uma nova vertical, use o template de [Diagnóstico](templates/diagnostico/diagnostico.md) para mapear o estado atual em 6 dimensões. Versão interativa em [HTML](templates/diagnostico/diagnostico.html).

### 3. Delivery Follow-up

A cada cadência quinzenal, use o [Delivery Follow-up](templates/delivery-follow-up/delivery-follow-up.md) para comunicar progresso à liderança. Formatos disponíveis:
- **Markdown** — leitura direta no GitHub
- **HTML** — [versão visual executiva](templates/delivery-follow-up/delivery-follow-up.html)
- **PPTX** — gere com `python generate_pptx.py dados.json`

### 4. Plano de Ação

Quando um problema exigir intervenção estruturada, use o [Plano de Ação](templates/plano-de-acao/plano-de-acao.md) com ondas de execução. Versão interativa em [HTML](templates/plano-de-acao/plano-de-acao.html).

---

## Estrutura do Repositório

```
TR-Change-System/
├── playbooks/
│   └── change-agent.md            # Playbook completo do Change Agent
├── templates/
│   ├── diagnostico/
│   │   ├── diagnostico.md          # Template de diagnóstico (Markdown)
│   │   └── diagnostico.html        # Versão visual interativa
│   ├── delivery-follow-up/
│   │   ├── delivery-follow-up.md   # Template de follow-up (Markdown)
│   │   ├── delivery-follow-up.html # Versão visual executiva
│   │   └── generate_pptx.py       # Gerador de PPTX
│   ├── plano-de-acao/
│   │   ├── plano-de-acao.md        # Template de plano de ação (Markdown)
│   │   └── plano-de-acao.html      # Versão visual interativa
│   └── feedback-loop/
│       ├── feedback-loop.md        # Template de feedback loop trimestral (Markdown)
│       └── feedback-loop.html      # Versão visual interativa
├── rituais/
│   └── governanca.md              # 4 rituais do Change Agent (cadências, agendas, critérios)
├── guias/
│   ├── metricas-de-fluxo.md       # Guia de adoção progressiva de métricas de fluxo
│   └── linguagem-de-produto.md    # Padrão de linguagem de produto para itens de trabalho
├── assets/
│   ├── img/                        # Imagens e ilustrações
│   └── css/                        # CSS compartilhado
├── ROADMAP.md                      # Roadmap do repositório
└── LICENSE
```

---

## Roadmap

Veja o [ROADMAP.md](ROADMAP.md) para as próximas entregas planejadas.

| Semana | Entrega |
|---|---|
| **S1** | Playbook, Diagnóstico, Delivery Follow-up, Plano de Ação, Guia de Métricas de Fluxo |
| **S2** (atual) | Rituais de governança, Guia de linguagem de produto, Feedback Loop |
| **S3** | Guia de dashboards e indicadores, Sprint Health Check |
| **S4** | Guia de roadmap trimestral, Fluxo de gestão de demandas |

---

## Identidade Visual

Paleta baseada no padrão Thomson Reuters:

| Token | Cor | Uso |
|---|---|---|
| `--tr-green-dark` | `#133C2C` | Headers, barras principais |
| `--sem-green` | `#22C55E` | Status: ok / concluído |
| `--sem-amber` | `#F59E0B` | Status: atenção / replan |
| `--sem-red` | `#EF4444` | Status: bloqueado / crítico |

CSS compartilhado disponível em [`assets/css/change-system.css`](assets/css/change-system.css).

---

## Como Contribuir

1. Abra uma [Issue](https://github.com/mmbTR/TR-Change-System/issues) para propor melhorias ou novos artefatos
2. Use o template de [Nova Trilha](.github/ISSUE_TEMPLATE/nova-trilha.md) para propostas estruturadas
3. Pull requests são bem-vindos — mantenha o padrão visual e a linguagem em PT-BR

---

## Licença

[MIT](LICENSE) — Thomson Reuters · PE International · 2026
