# FastAPI CRUD Application

A lightweight RESTful API built with **FastAPI** that demonstrates standard **CRUD** (Create, Read, Update, Delete) operations using an in-memory Python dictionary.

## Prerequisites

- Python 3.10 or higher
- `pip` or `uv` package manager

## Installation

1. Install FastAPI with its standard dependencies:
   ```bash
   pip install "fastapi[standard]"
   ```

## Running the Application

1. Start the development server from the directory containing `main.py`:
   ```bash
   fastapi dev main.py
   ```
2. The API will start at `http://127.0.0.1:8000`.
3. Open your browser and go to **`http://127.0.0`** to test all endpoints using the interactive Swagger UI.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **POST** | `/items/{item_id}` | Create a new item with a unique ID |
| **GET** | `/items/` | Retrieve all stored items |
| **GET** | `/items/{item_id}` | Retrieve a specific item by its ID |
| **PUT** | `/items/{item_id}` | Update an existing item by its ID |
| **DELETE** | `/items/{item_id}` | Delete an item by its ID |

## Sample Request Body (`POST` / `PUT`)

```json
{
  "name": "Laptop",
  "description": "14-inch ultrabook",
  "price": 1200.50
}
```
