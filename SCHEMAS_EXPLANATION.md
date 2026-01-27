# Pydantic Schemas - Complete Guide

## 📚 Table of Contents
- [What are Schemas?](#what-are-schemas)
- [Why Do We Need Schemas?](#why-do-we-need-schemas)
- [Schema Types Explained](#schema-types-explained)
- [How Schemas Work with FastAPI](#how-schemas-work-with-fastapi)
- [Schema Structure in This Project](#schema-structure-in-this-project)
- [Examples and Usage](#examples-and-usage)

---

## 🤔 What are Schemas?

**Schemas** are Pydantic models that define the **structure and validation rules** for data in your API. They act as a contract between:
- **Your API** (what data it expects/receives)
- **Your Database Models** (SQLAlchemy models)
- **Your Clients** (frontend, mobile apps, etc.)

Think of schemas as **data validators and transformers**:
- ✅ They validate incoming data (is it the right type? required fields present?)
- ✅ They serialize outgoing data (format it properly for JSON responses)
- ✅ They automatically generate API documentation (Swagger/OpenAPI)

---

## 🎯 Why Do We Need Schemas?

### 1. **Separation of Concerns**
- **Models** (`app/models/`) = Database structure (SQLAlchemy)
- **Schemas** (`app/schemas/`) = API structure (Pydantic)
- They serve different purposes and can evolve independently

### 2. **Data Validation**
Schemas automatically validate data before it reaches your database:
```python
# Without schemas: You might get invalid data
# With schemas: Invalid data is rejected with clear error messages
```

### 3. **API Documentation**
FastAPI automatically generates interactive API docs from your schemas:
- Visit `http://localhost:8000/docs` to see your API documentation
- All request/response formats are documented automatically

### 4. **Type Safety**
Schemas provide type hints that help catch errors early:
```python
# Your IDE knows what fields exist and their types
client: ClientResponse = get_client(1)  # IDE knows client.name exists
```

---

## 📋 Schema Types Explained

For each model, we create **multiple schema types** for different use cases:

### 1. **Base Schema** (`*Base`)
Contains common fields shared across create/update/response schemas.

**Example:**
```python
class ClientBase(BaseModel):
    name: str
    api_key: str
```

### 2. **Create Schema** (`*Create`)
Used for **POST requests** (creating new records).
- Includes all required fields
- Excludes auto-generated fields (IDs, timestamps)

**Example:**
```python
class ClientCreate(ClientBase):
    pass  # Inherits name and api_key from ClientBase
```

**Usage:**
```python
@app.post("/clients/", response_model=ClientResponse)
async def create_client(client: ClientCreate):
    # client.name and client.api_key are validated
    # client.client_id doesn't exist (will be auto-generated)
```

### 3. **Update Schema** (`*Update`)
Used for **PUT/PATCH requests** (updating existing records).
- All fields are **optional** (you can update just one field)
- Excludes auto-generated fields

**Example:**
```python
class ClientUpdate(BaseModel):
    name: Optional[str] = None
    api_key: Optional[str] = None
```

**Usage:**
```python
@app.patch("/clients/{client_id}")
async def update_client(client_id: int, client: ClientUpdate):
    # client.name might be None (not provided)
    # client.api_key might be None (not provided)
    # Update only the fields that were provided
```

### 4. **Response Schema** (`*Response`)
Used for **GET requests** (returning data to clients).
- Includes **all fields** including auto-generated ones (IDs, timestamps)
- Used in `response_model` parameter

**Example:**
```python
class ClientResponse(ClientBase):
    client_id: int  # Auto-generated
    created_at: datetime  # Auto-generated
    updated_at: datetime  # Auto-generated
```

**Usage:**
```python
@app.get("/clients/{client_id}", response_model=ClientResponse)
async def get_client(client_id: int):
    db_client = get_client_from_db(client_id)
    return db_client  # Automatically converted to ClientResponse
```

### 5. **InDB Schema** (`*InDB`)
Similar to Response, used internally for database operations.
- Currently same as Response, but can be extended for internal use

---

## 🔄 How Schemas Work with FastAPI

### Request Flow (POST/PUT/PATCH)

```
1. Client sends JSON → FastAPI receives it
2. FastAPI validates against Create/Update schema
3. If valid → Your route handler receives validated data
4. If invalid → FastAPI returns 422 error with details
```

**Example:**
```python
@app.post("/clients/", response_model=ClientResponse)
async def create_client(client: ClientCreate):
    # 'client' is already validated:
    # - client.name is a string (not None, not empty)
    # - client.api_key is a string (not None, not empty)
    # - client.client_id doesn't exist (as expected)
    
    # Create in database
    db_client = create_client_in_db(client)
    return db_client  # Automatically serialized as ClientResponse
```

### Response Flow (GET)

```
1. Your route handler returns SQLAlchemy model
2. FastAPI converts to Response schema
3. FastAPI serializes to JSON
4. Client receives formatted JSON
```

**Example:**
```python
@app.get("/clients/{client_id}", response_model=ClientResponse)
async def get_client(client_id: int):
    db_client = get_client_from_db(client_id)  # SQLAlchemy model
    return db_client  # FastAPI converts to ClientResponse automatically
```

---

## 📁 Schema Structure in This Project

```
app/schemas/
├── __init__.py              # Exports all schemas
├── client.py                # Client schemas
├── clientUser.py            # ClientUser schemas
├── kycSubmission.py         # KYCSubmission schemas
├── kycDocument.py           # KYCDocument schemas
├── userClaim.py             # UserClaim schemas
└── verificationReview.py   # VerificationReview schemas
```

Each schema file follows the same pattern:
1. Import necessary types (BaseModel, Field, datetime, etc.)
2. Define Base schema
3. Define Create schema (inherits from Base)
4. Define Update schema (all fields optional)
5. Define Response schema (includes all fields)
6. Define InDB schema (same as Response for now)

---

## 💡 Examples and Usage

### Example 1: Creating a Client

**Request (POST /clients/):**
```json
{
  "name": "Acme Corp",
  "api_key": "secret-key-123"
}
```

**FastAPI validates using `ClientCreate` schema:**
- ✅ `name` is present and is a string
- ✅ `api_key` is present and is a string
- ❌ `client_id` is NOT expected (will be auto-generated)

**Response:**
```json
{
  "client_id": 1,
  "name": "Acme Corp",
  "api_key": "secret-key-123",
  "created_at": "2024-01-22T10:30:00Z",
  "updated_at": "2024-01-22T10:30:00Z"
}
```

**Code:**
```python
@app.post("/clients/", response_model=ClientResponse)
async def create_client(client: ClientCreate):
    # Create client in database
    db_client = Client(
        name=client.name,
        api_key=client.api_key
    )
    db.add(db_client)
    db.commit()
    return db_client  # Returns ClientResponse automatically
```

### Example 2: Updating a Client

**Request (PATCH /clients/1):**
```json
{
  "name": "Acme Corporation"
}
```

**FastAPI validates using `ClientUpdate` schema:**
- ✅ `name` is optional (can be None)
- ✅ `api_key` is optional (can be None)
- Only provided fields are updated

**Code:**
```python
@app.patch("/clients/{client_id}", response_model=ClientResponse)
async def update_client(client_id: int, client: ClientUpdate):
    db_client = db.query(Client).filter(Client.client_id == client_id).first()
    
    if client.name is not None:
        db_client.name = client.name
    if client.api_key is not None:
        db_client.api_key = client.api_key
    
    db.commit()
    return db_client
```

### Example 3: Getting a Client

**Request (GET /clients/1):**

**Response:**
```json
{
  "client_id": 1,
  "name": "Acme Corporation",
  "api_key": "secret-key-123",
  "created_at": "2024-01-22T10:30:00Z",
  "updated_at": "2024-01-22T10:35:00Z"
}
```

**Code:**
```python
@app.get("/clients/{client_id}", response_model=ClientResponse)
async def get_client(client_id: int):
    db_client = db.query(Client).filter(Client.client_id == client_id).first()
    return db_client  # Automatically converted to ClientResponse
```

---

## 🔍 Field Validation

Schemas use **Pydantic Field** for validation:

```python
class ClientBase(BaseModel):
    name: str = Field(
        ...,  # Required field (Ellipsis means required)
        min_length=1,  # Minimum length
        max_length=255,  # Maximum length
        description="Client name"  # API documentation description
    )
```

**Common Field Validations:**
- `Field(...)` = Required field
- `Field(None)` = Optional field
- `min_length=1` = Minimum string length
- `max_length=255` = Maximum string length
- `description="..."` = Documentation description

---

## 🎨 Enums in Schemas

For fields with limited choices, we use Enums:

```python
class SubmissionStatus(str, Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
```

**Benefits:**
- Type safety (IDE autocomplete)
- Validation (only valid values accepted)
- Clear documentation

---

## 🔗 Relationship Between Models and Schemas

```
SQLAlchemy Model (app/models/)     →     Pydantic Schema (app/schemas/)
─────────────────────────────────         ─────────────────────────────
Client (database table)                  ClientCreate (API input)
                                         ClientUpdate (API input)
                                         ClientResponse (API output)
```

**Key Differences:**
- **Models** use SQLAlchemy types (`Column`, `Integer`, `String`)
- **Schemas** use Python types (`int`, `str`, `datetime`)
- **Models** define database relationships
- **Schemas** define API contracts

---

## ✅ Best Practices

1. **Always use schemas for API endpoints**
   - Don't accept raw dictionaries
   - Don't return raw SQLAlchemy models directly

2. **Use appropriate schema types**
   - `Create` for POST requests
   - `Update` for PUT/PATCH requests
   - `Response` for GET requests

3. **Keep schemas separate from models**
   - Models can have database-specific fields
   - Schemas should only include API-relevant fields

4. **Use Field() for validation**
   - Add min/max length constraints
   - Add descriptions for documentation

5. **Use Enums for limited choices**
   - Better than free-form strings
   - Provides validation and documentation

---

## 🚀 Next Steps

Now that you have schemas set up, you can:
1. Create API routes in `app/routes/`
2. Use schemas for request/response validation
3. View automatic API documentation at `/docs`
4. Build your API endpoints with type safety

---

## 📖 Additional Resources

- [Pydantic Documentation](https://docs.pydantic.dev/)
- [FastAPI Request Body](https://fastapi.tiangolo.com/tutorial/body/)
- [FastAPI Response Model](https://fastapi.tiangolo.com/tutorial/response-model/)
