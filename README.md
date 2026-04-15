# 🧾 Sistema de Órdenes - FastAPI

## 📌 Descripción

API REST desarrollada con FastAPI, SQLModel y Pydantic para la gestión de órdenes de compra.

Permite:

- Crear productos
- Crear órdenes con múltiples productos
- Calcular automáticamente el total
- Listar órdenes con paginación
- Consultar órdenes con detalle

---

## 🧠 Tecnologías utilizadas

- FastAPI
- SQLModel
- SQLite
- Pydantic
- Uvicorn

---

## 📂 Estructura del proyecto

```
app/
│
├── main.py
├── db.py
│
├── models/
├── schemas/
├── services/
└── routers/
```

---

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone <tu-repo>
cd <tu-repo>
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

Activar:

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 🚀 Ejecución

```bash
uvicorn app.main:app --reload
```

---

## 📡 Endpoints principales

### 📦 Crear producto

POST `/products`

```json
{
  "name": "Teclado",
  "price": 1000
}
```

---

### 🧾 Crear orden

POST `/orders`

```json
{
  "user_email": "test@mail.com",
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ]
}
```

---

### 🔍 Obtener orden

GET `/orders/{id}`

---

### 📄 Listar órdenes (paginado)

GET `/orders?offset=0&limit=10`

---

## ✅ Validaciones implementadas

- Producto debe existir
- Cantidad debe ser mayor a 0
- Email válido
- Total calculado automáticamente

---

## 🧠 Decisiones técnicas

- Separación de modelos y schemas
- Lógica de negocio en capa de servicios
- Uso de SQLModel para ORM
- Patrón Unit of Work mediante sesión de base de datos

---

## 📬 Entrega

Subir el repositorio a GitHub y compartir el link según consigna.
