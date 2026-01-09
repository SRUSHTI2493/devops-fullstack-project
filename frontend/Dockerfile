# 1️⃣ Base image
# Node image for building React app
FROM node:18-alpine

# 2️⃣ Set working directory
WORKDIR /app

# 3️⃣ Copy package files first
# Improves build caching
COPY package*.json ./

# 4️⃣ Install dependencies
RUN npm install

# 5️⃣ Copy rest of React code
COPY . .

# 6️⃣ Expose React port
EXPOSE 3000

# 7️⃣ Start React app
CMD ["npm", "start"]


