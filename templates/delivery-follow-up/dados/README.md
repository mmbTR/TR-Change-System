# Dados de Delivery Follow-up

Esta pasta armazena os JSONs exportados do [Delivery Follow-up Interativo](../delivery-follow-up.html), versionados por período.

---

## Convenção de nomes

```
{produto}_{periodo}.json
```

Exemplos:
- `plataforma-cloud_sprint-14-q2-2026.json`
- `plataforma-fiscal_sprint-07-q1-2026.json`
- `erp-contabil_q2-2026-quinzena-1.json`

O nome é gerado automaticamente pelo botão **Exportar JSON** do template interativo.

---

## Fluxo de trabalho

1. Abra o template HTML (`delivery-follow-up.html`) localmente no navegador
2. Preencha todos os campos do follow-up do período
3. Clique **Exportar JSON** — um arquivo `.json` será baixado
4. Mova o arquivo para esta pasta (`dados/`)
5. Gere a apresentação executiva em PPTX:

```bash
cd templates/delivery-follow-up
pip install python-pptx          # apenas na primeira vez
python generate_pptx.py dados/plataforma-cloud_sprint-14-q2-2026.json
```

O PPTX será gerado na mesma pasta com o mesmo nome (ex: `plataforma-cloud_sprint-14-q2-2026.pptx`).

6. Comite e faça push:

```bash
git add templates/delivery-follow-up/dados/plataforma-cloud_sprint-14-q2-2026.*
git commit -m "followup: Plataforma Cloud · Sprint 14 · Q2 2026"
git push
```

---

## Visualizar um follow-up anterior

1. Abra o template HTML (`delivery-follow-up.html`) no navegador
2. Clique **Importar JSON**
3. Selecione o `.json` desejado desta pasta
4. Todos os campos serão preenchidos automaticamente

---

## Histórico

O versionamento é feito pelo **git**. Para ver a evolução de um follow-up:

```bash
git log --oneline -- templates/delivery-follow-up/dados/
```

Para comparar dois períodos, use `diff` entre os JSONs ou abra cada um no template.

---

*Pasta do TR Change System. Contribua com melhorias via [Issues](https://github.com/mmbTR/TR-Change-System/issues).*
