# El Taller del Gordo Friki - Full-Stack App

¡Bienvenido al repositorio oficial del nuevo sistema integral para **El Taller del Gordo Friki**! Este proyecto representa la evolución tecnológica de nuestra marca, pasando de una *Landing Page* estática a una aplicación Full-Stack moderna, rápida y escalable.

El propósito central de este repositorio es doble:
1. **Valor de Negocio:** Construir una plataforma que automatice procesos, ofrezca una mejor experiencia a nuestros clientes y eleve la profesionalidad de los servicios del taller.
2. **Valor Educativo (Portfolio):** Servir como una demostración técnica (CV) que ilustra buenas prácticas de desarrollo moderno, arquitecturas limpias, contenedores e integración continua.

---

## 🌳 Estructura del Proyecto (Monorepo)

Adoptamos una arquitectura limpia dividiendo el código en dos directorios principales para mantener separación de responsabilidades, pero unificando el control de versiones en un solo repositorio.

```text
Gordo-Friki-FullStack/
├── .github/                  # Configuración de GitHub (Acciones/CI)
│   └── workflows/
│       └── ci.yml            # Pipeline de Integración Continua (Build y Test)
├── frontend/                 # Aplicación Cliente (User Interface)
│   ├── public/               # Assets estáticos y favicon
│   ├── src/
│   │   ├── assets/           # Imágenes y estilos globales
│   │   ├── components/       # Componentes de React reutilizables (Botones, Tarjetas, etc.)
│   │   ├── hooks/            # Hooks personalizados de React (Lógica de estado)
│   │   ├── pages/            # Vistas principales de la aplicación (Home, Login, Dashboard)
│   │   ├── services/         # Integración con la API (Peticiones HTTP con Axios/Fetch)
│   │   ├── App.tsx           # Componente raíz
│   │   └── main.tsx          # Punto de entrada de la aplicación Vite
│   ├── index.html            # Plantilla HTML base
│   ├── package.json          # Dependencias y scripts de Node.js
│   └── vite.config.ts        # Configuración del empaquetador Vite
├── backend/                  # API y Lógica de Servidor
│   ├── api/                  # Endpoints y Controladores (Rutas REST)
│   ├── core/                 # Configuraciones globales, seguridad y variables de entorno
│   ├── db/                   # Conexión a la base de datos (Motor SQLAlchemy)
│   ├── models/               # Modelos ORM (Representación de tablas en base de datos)
│   ├── schemas/              # Esquemas Pydantic (Validación de datos de entrada/salida)
│   ├── venv/                 # Entorno virtual de dependencias de Python (ignorado por Git)
│   └── main.py               # Punto de entrada de la API FastAPI
├── .gitignore                # Reglas de exclusión de archivos para Git
└── README.md                 # Este documento
```

---

## 🛠️ Tecnologías y Qué Problemas Resuelven

Este stack ha sido cuidadosamente seleccionado basándose en rendimiento, modernidad y la demanda actual del mercado laboral tecnológico.

### 1. Frontend (La cara visible)
*   **React:** Biblioteca de JavaScript para construir interfaces de usuario.
    *   *Problema que resuelve:* Evita el "Spaghetti Code" de manipular el DOM manualmente (como con jQuery o JS puro). React utiliza componentes reutilizables y un DOM virtual que hace que las actualizaciones de la interfaz sean veloces y predecibles.
*   **Vite:** Empaquetador y entorno de desarrollo.
    *   *Problema que resuelve:* Herramientas antiguas como *Create React App (Webpack)* tardan mucho en arrancar y compilar cuando el proyecto crece. Vite usa módulos nativos del navegador (ES modules), haciendo que el arranque sea casi instantáneo (milisegundos) y la experiencia del desarrollador (HMR) sea sumamente fluida.
*   **TypeScript:** Superconjunto de JavaScript que añade tipado estático.
    *   *Problema que resuelve:* Evita errores silenciosos en tiempo de ejecución. Nos obliga a declarar si una variable es un texto o un número, logrando que el editor de código nos avise de errores antes de siquiera guardar el archivo.

### 2. Backend (El cerebro y la lógica)
*   **FastAPI (Python):** Framework moderno para construir APIs de alto rendimiento.
    *   *Problema que resuelve:* Es increíblemente rápido (casi al nivel de NodeJS/Go) gracias a su naturaleza asíncrona. Además, autogenera documentación de la API (Swagger UI) automáticamente basada en el código, reduciendo el trabajo manual.
*   **Pydantic:** Librería de validación de datos (usada nativamente por FastAPI).
    *   *Problema que resuelve:* Se asegura de que si la API espera un email o un número entero, rechace automáticamente la petición si recibe un texto mal formateado, ahorrando cientos de líneas de código de validaciones manuales `if/else`.

### 3. Base de Datos (La memoria)
*   **PostgreSQL:** Sistema de gestión de bases de datos relacional open source.
    *   *Problema que resuelve:* Proporciona un almacenamiento robusto, seguro y estructurado. A diferencia de las bases de datos NoSQL, garantiza la integridad de los datos (ej. "Un pedido no puede existir sin un cliente válido") mediante reglas relacionales estrictas.
*   **SQLAlchemy y Alembic:** ORM (Object-Relational Mapping) y Gestor de Migraciones.
    *   *Problema que resuelve:* SQLAlchemy nos permite interactuar con la base de datos usando código Python en lugar de escribir sentencias SQL crudas (evitando inyecciones SQL y haciendo el código más legible). Alembic, por su parte, lleva un control de versiones (historial) de los cambios en la base de datos, permitiéndonos "viajar en el tiempo" si rompemos una tabla.

### 4. DevOps y CI/CD (Despliegue y Automatización)
*   **GitHub Actions:** Servicio de integración continua (CI).
    *   *Problema que resuelve:* Cada vez que empujes código a la rama `main`, unos robots en la nube (Runners) compilarán el Frontend y verificarán el Backend para asegurar que el código no está roto. Es una red de seguridad antes de pasar a producción.
*   **Docker (Próximamente):** Contenedores.
    *   *Problema que resuelve:* Elimina el clásico problema de *"En mi máquina sí funciona"*. Docker empaqueta la aplicación con su propio sistema operativo en miniatura, garantizando que corra exactamente igual en tu laptop que en los servidores de la nube.

---

## 🚀 Cómo Empezar (Modo Local)

### Levantar el Backend
1. Abre una terminal y navega: `cd backend`
2. Activa el entorno virtual: `source venv/bin/activate` (Linux/Mac) o `.\venv\Scripts\activate` (Windows).
3. Inicia el servidor: `fastapi dev main.py` o `uvicorn main:app --reload`
4. Visita la documentación interactiva autogenerada en: `http://localhost:8000/docs`

### Levantar el Frontend
1. Abre otra terminal y navega: `cd frontend`
2. Inicia el entorno de desarrollo: `npm run dev`
3. Visita tu aplicación React en: `http://localhost:5173`
