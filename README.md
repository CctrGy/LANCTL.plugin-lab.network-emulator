# LANLAB Network Emulator

Complemento de laboratorio para LANIP. No solicita `network.scan`, credenciales ni acceso a
transportes. Los escenarios se administran con `lanip lab` y se guardan en el almacenamiento
aislado `plugin-storage/lanctl.lab.network-emulator`.

Consulta `docs/LANLAB.md` para comandos, formato y límites de seguridad.


## Repositorio independiente

El código de este plugin se mantiene separado de LANCTL. Para desarrollar en
checkouts hermanos:

```powershell
python -m pip install -e ../lanctl
python -m pip install -r requirements-dev.txt
python -m pytest -q
python tools/build.py
```

La dependencia de desarrollo es el SDK/Core de LANCTL instalado; su código no
se copia a este repositorio. `tools/build.py` genera el paquete en `dist/` y
excluye Git, herramientas, tests y secretos. Para firmarlo, añade
`--signing-key RUTA_A_CLAVE_PRIVADA`, guardando la clave fuera del repositorio.
Los plugins trusted requieren firma y confianza explícita para activarse.

Publica el `.lcp` como artefacto de una versión. El repositorio LANCTL consume
paquetes de versiones concretas, no necesita incluir estas fuentes.
