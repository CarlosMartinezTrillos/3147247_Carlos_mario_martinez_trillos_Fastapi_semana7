
# API Optimizada - Restaurante Sabor Gourmet (Tipo A)
**Estudiante:** MARTINEZ TRILLOS
**Dominio asignado:** Restaurante Sabor Gourmet
**Entidad principal:** Plato
**Prefijo DB:** `food_`
**Tipo genérico:** A (Gestión de Datos)

## Contenido
- Código base para pruebas de Redis Caching (Práctica 23)
- Modelos y consultas optimizadas (Práctica 24)
- Middleware simple de rate limiting (Práctica 25)
- Endpoint /metrics para Prometheus (Práctica 26)
- Documentos originales en `docs/` y `practicas/`

## Requisitos
```bash
python -m venv venv
source venv/bin/activate   # o venv\Scripts\activate en Windows
pip install -r requirements.txt
```

## Ejecutar
```bash
uvicorn app.main:app --reload --port 8000
```

## Notas
- Los archivos de `docs/` contienen las instrucciones y prácticas entregadas por el instructor.
- El cache usa la clave prefijada `food_:` para diferenciar registros del dominio asignado.
