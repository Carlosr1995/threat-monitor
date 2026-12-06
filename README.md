# 🛡️ threat-monitor — Monitor the Situation

Panel de inteligencia de amenazas con el catálogo **KEV (Known Exploited Vulnerabilities)** de CISA: vulnerabilidades que ya están siendo explotadas activamente.

🔗 **Demo en vivo:** https://carlosr1995.github.io/threat-monitor/

## Qué hace

- Descarga el catálogo KEV oficial de CISA
- Genera una página HTML con todas las CVE (fecha, CVE, fabricante, vulnerabilidad)
- Buscador en tiempo real por CVE o fabricante
- Se actualiza solo todos los días con GitHub Actions

## Cómo funciona

1. `kev.py` consulta el catálogo KEV y genera `index.html`
2. GitHub Actions (`.github/workflows/update.yml`) ejecuta el script cada día a las 9:00 UTC
3. Si hay cambios, hace commit automático
4. GitHub Pages publica la página actualizada

## Tecnologías

Python · HTML/CSS/JavaScript · GitHub Actions · GitHub Pages

## Uso local

```
git clone https://github.com/Carlosr1995/threat-monitor.git
cd threat-monitor
py -m pip install requests
py kev.py
```

Luego abre `index.html` en el navegador.

## Fuente de datos

[CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

## Próximas mejoras

- Gráfico de top fabricantes afectados
- Enriquecer con puntuación CVSS/EPSS
- Filtro por fecha

## Autor

Carlos Rafael — Estudiante de Ciberseguridad | Aspirante a Analista SOC
[GitHub](https://github.com/Carlosr1995)
