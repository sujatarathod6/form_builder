#!/bin/bash

# Form Builder SOA - Project Generator Script
# This script generates the complete project structure with all files

PROJECT_ROOT="/home/claude/form-builder-soa"
cd $PROJECT_ROOT

echo "🚀 Generating Form Builder SOA Project..."

# Create all necessary directories
echo "📁 Creating directory structure..."
mkdir -p services/{gateway,form-service,artifact-service,bootcamp-service,validation-service,communication-service}/{app,alembic/versions}
mkdir -p services/gateway/app/{core,clients,orchestrators,api}
mkdir -p services/form-service/app/{models,schemas,services,api}
mkdir -p services/artifact-service/app/{models,schemas,services,api}
mkdir -p services/bootcamp-service/app/{models,schemas,services,api}
mkdir -p services/validation-service/app/{validators,schemas,api}
mkdir -p services/communication-service/app/{services,schemas,api}
mkdir -p frontend/src/{features/{admin,artifacts,auth,bootcamp}/{components,hooks,services,store},shared/{components,hooks},lib,types,styles}
mkdir -p frontend/public

echo "✅ Directory structure created"

# Create __init__.py files
echo "📝 Creating __init__.py files..."
find services -type d -name "app" -o -name "core" -o -name "clients" -o -name "orchestrators" -o -name "api" -o -name "models" -o -name "schemas" -o -name "services" -o -name "validators" | while read dir; do
    touch "$dir/__init__.py"
done

echo "✅ Python packages initialized"
echo "🎉 Project structure generated successfully!"

