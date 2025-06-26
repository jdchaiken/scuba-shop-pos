#!/bin/bash

echo "🔄 Building Docker containers..."
docker-compose -f docker-compose.yml up -d --build

echo "🚀 Starting all services..."
docker-compose up -d

echo "⏳ Waiting for PostgreSQL to initialize..."
sleep 10

echo "🛠 Migrating Django DB..."
docker-compose exec backend python manage.py migrate

echo "✅ Seeding admin user (optional)..."
docker-compose exec backend python manage.py createsuperuser || true

echo "🌐 Application running at:"
echo "Backend ➡️ http://localhost:8000/"
echo "Frontend ➡️ http://localhost:5173/"