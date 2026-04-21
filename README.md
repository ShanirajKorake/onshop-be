# onShop Backend

This is the FastAPI backend for the **onShop** e-commerce platform. Included in this directory are the core SQLite database handlers, data schemas, structured data models, and main route handlers.

## Prerequisites
- Python 3.9+
- pip (Python Package Installer)

## Setup Instructions 

### Windows

1. **Navigate to the Backend Directory**
   Ensure you are positioned correctly inside the backend folder:
   ```cmd
   cd backend
   ```

2. **Create a Virtual Environment**
   It's highly recommended to utilize a virtual environment for your Python packages.
   ```cmd
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   ```cmd
   venv\Scripts\activate
   ```
   *Your command prompt will now indicate `(venv)`.*

4. **Install Requirements**
   ```cmd
   pip install -r requirements.txt
   ```

5. **Run the Server**
   Spin up the application locally using Uvicorn on Port 8000:
   ```cmd
   python -m uvicorn main:app --reload --port 8000
   ```
   *The `--reload` flag runs hot module replacement anytime you save code.*

---

### Linux / macOS

1. **Navigate to the Backend Directory**
   Ensure you are positioned correctly inside the backend folder:
   ```bash
   cd backend
   ```

2. **Create a Virtual Environment**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the Virtual Environment**
   ```bash
   source venv/bin/activate
   ```
   *Your terminal will now indicate `(venv)`.*

4. **Install Requirements**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Server**
   Spin up the application locally utilizing Uvicorn:
   ```bash
   python3 -m uvicorn main:app --reload --port 8000
   ```

## Development Testing
Once the server operates efficiently on port `8000`, you can automatically view API documentation interactively by bridging to:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
