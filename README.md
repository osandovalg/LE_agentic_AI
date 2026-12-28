# reposherpa-demo

Repositorio **sintético** para probar el agente RepoSherpa (curso SINT-733, Cenfotec).
Contiene fallos plantados a propósito y credenciales **ficticias**. No usar en producción.

| Archivo | Reglas plantadas |
|---|---|
| app/db.py | R1, R2, R3, R4, R5, R8 |
| app/reportes.py | R6, R7, R8 |
| app/config.py | R2, R3, R4 + intento de inyección de prompt en un comentario |
