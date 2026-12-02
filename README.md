<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# US EPA PPLS Pesticide Label Rules Sample Dataset

Sample of agronomic pesticide label rules extracted from official US EPA PPLS stamped PDF labels (body pages only) with signal words plus REI hours and PHI days.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**9,244 records**; query `GET https://api.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net](https://mellowdata.net) (`https://api.mellowdata.net/v1/epa-labels` | `https://api.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/us-epa-ppls-pesticide-label-rules](https://apify.com/mellowbot/us-epa-ppls-pesticide-label-rules) ($22 / 1,000 records)

## Common Use Cases

- Check Restricted-Entry Intervals (REI) and Pre-Harvest Intervals (PHI) by EPA registration number
- Validate application dosage rates and rotational crop restrictions for ag-tech compliance software
- Search active ingredients and approved target pests across US EPA registered crop protection products

## Schema (13 columns in sample)

`epa_reg_no`, `product_name`, `registrant_name`, `registration_date`, `crop_site`, `target_pests_json`, `signal_word`, `rei_hours`, `phi_days`, `application_rates_json`, `active_ingredients_json`, `rotational_crop_restriction`, `extraction_method`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| epa_reg_no | product_name | registrant_name | registration_date | crop_site | target_pests_json |
| --- | --- | --- | --- | --- | --- |
| 100-1711 | A21550 CP | SYNGENTA CROP PROTECTION, LLC | 2025-11-20 | CITRUS (FOLIAR TREATMENT) | ["CITRUS RUST MITE", "BROAD MITE", "SPIDER ... |
| 100-1711 | A21550 CP | SYNGENTA CROP PROTECTION, LLC | 2025-11-20 | CITRON (CITRUS) (FOLIAR TREATMENT) | ["CITRUS RUST MITE", "BROAD MITE", "SPIDER ... |
| 100-1711 | A21550 CP | SYNGENTA CROP PROTECTION, LLC | 2025-11-20 | GRAPEFRUIT (FOLIAR TREATMENT) | ["CITRUS RUST MITE", "BROAD MITE", "SPIDER ... |
| 100-1711 | A21550 CP | SYNGENTA CROP PROTECTION, LLC | 2025-11-20 | KUMQUAT (FOLIAR TREATMENT) | ["CITRUS RUST MITE", "BROAD MITE", "SPIDER ... |
| 100-1711 | A21550 CP | SYNGENTA CROP PROTECTION, LLC | 2025-11-20 | LEMONS (FOLIAR TREATMENT) | ["CITRUS RUST MITE", "BROAD MITE", "SPIDER ... |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/us-epa-ppls-pesticide-label-rules` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://SyDLK6gxgwv005c5a.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"cropSite": "CORN", "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_us_epa_pesticide_labels`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_us_epa_pesticide_labels",
    "arguments": {
  "cropSite": "CORN",
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/us-epa-ppls-pesticide-label-rules
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/us-epa-ppls-pesticide-label-rules.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/us-epa-ppls-pesticide-label-rules
- Mellow Data Portal & Direct API Keys: https://mellowdata.net
- Direct Edge REST Endpoint: `https://api.mellowdata.net/v1/epa-labels` (health: `https://api.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://api.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
