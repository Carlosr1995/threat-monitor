import json
import urllib.request
from html import escape

URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

with urllib.request.urlopen(URL) as r:
    vulns = json.load(r)["vulnerabilities"]

vulns.sort(key=lambda v: v["dateAdded"], reverse=True)

filas = ""
for v in vulns:
    filas += (
        f"<tr><td>{v['dateAdded']}</td>"
        f"<td>{escape(v['cveID'])}</td>"
        f"<td>{escape(v['vendorProject'])}</td>"
        f"<td>{escape(v['vulnerabilityName'])}</td></tr>\n"
    )

html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Monitor the Situation</title>
<style>
body {{ font-family: sans-serif; background:#0d1117; color:#e6edf3; margin:2rem; }}
table {{ border-collapse:collapse; width:100%; }}
th, td {{ border-bottom:1px solid #30363d; padding:6px 10px; text-align:left; }}
th {{ color:#58a6ff; }}
input {{ padding:8px; width:300px; margin-bottom:1rem; background:#161b22; color:#e6edf3; border:1px solid #30363d; }}
</style></head><body>
<h1>Monitor the Situation</h1>
<p>Total de vulnerabilidades explotadas (CISA KEV): <b>{len(vulns)}</b></p>
<input id="q" placeholder="Buscar CVE o fabricante...">
<table id="tabla">
<tr><th>Fecha</th><th>CVE</th><th>Fabricante</th><th>Vulnerabilidad</th></tr>
{filas}</table>
<script>
document.getElementById("q").addEventListener("input", function() {{
  var t = this.value.toLowerCase();
  document.querySelectorAll("#tabla tr").forEach(function(tr, i) {{
    if (i === 0) return;
    tr.style.display = tr.textContent.toLowerCase().includes(t) ? "" : "none";
  }});
}});
</script>
</body></html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Listo: index.html con", len(vulns), "CVE")