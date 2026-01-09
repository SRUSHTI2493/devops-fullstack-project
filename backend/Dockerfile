# 1️⃣ Base image
# We use official Python image (lightweight version)
FROM python:3.11-slim

# 2️⃣ Set working directory inside container
# All commands will run inside /app
WORKDIR /app

# 3️⃣ Copy requirements file first
# This helps Docker cache dependencies
COPY requirements.txt .

# 4️⃣ Install Python dependencies
# --no-cache-dir keeps image small
RUN pip install --no-cache-dir -r requirements.txt

# 5️⃣ Copy rest of backend code
COPY . .

# 6️⃣ Expose port
# Flask runs on port 5000
EXPOSE 5000

# 7️⃣ Command to run the app
# This runs when container starts
CMD ["python", "app.py"]

