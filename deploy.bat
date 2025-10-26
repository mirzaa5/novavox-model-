@echo off
REM Medical Agent Deployment Script for Windows
REM This script helps you build, run, and deploy the Medical Agent

setlocal enabledelayedexpansion

echo ==========================================
echo   Medical Agent - Deployment Script
echo ==========================================
echo.

REM Check if .env file exists
if not exist .env (
    echo ERROR: .env file not found!
    echo Creating .env from template...
    if exist env_template.txt (
        copy env_template.txt .env
        echo WARNING: Please edit .env and add your API keys!
        pause
        exit /b 1
    ) else (
        echo ERROR: env_template.txt not found!
        pause
        exit /b 1
    )
)

REM Check if Docker is installed
where docker >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Docker is not installed!
    echo Please install Docker Desktop from: https://docs.docker.com/get-docker/
    pause
    exit /b 1
)
echo ✓ Docker is installed

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    docker compose version >nul 2>&1
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Docker Compose is not installed!
        pause
        exit /b 1
    )
)
echo ✓ Docker Compose is installed
echo.

REM Parse command
set COMMAND=%1
if "%COMMAND%"=="" set COMMAND=help

if "%COMMAND%"=="build" goto build
if "%COMMAND%"=="run" goto run
if "%COMMAND%"=="run-ngrok" goto run-ngrok
if "%COMMAND%"=="stop" goto stop
if "%COMMAND%"=="restart" goto restart
if "%COMMAND%"=="logs" goto logs
if "%COMMAND%"=="clean" goto clean
if "%COMMAND%"=="ingest" goto ingest
if "%COMMAND%"=="shell" goto shell
if "%COMMAND%"=="status" goto status
if "%COMMAND%"=="help" goto help
goto help

:build
echo Building Docker image...
docker-compose build
echo.
echo ✓ Docker image built successfully!
goto end

:run
echo Starting Medical Agent...
docker-compose up -d
echo.
echo ✓ Medical Agent is running!
echo.
echo Access your app at: http://localhost:8501
echo View logs: docker-compose logs -f
goto end

:run-ngrok
echo Starting Medical Agent with ngrok...
docker-compose --profile with-ngrok up -d
echo.
echo ✓ Medical Agent with ngrok is running!
echo.
echo Local access: http://localhost:8501
echo ngrok dashboard: http://localhost:4040
echo.
echo Check ngrok dashboard for your public URL
goto end

:stop
echo Stopping Medical Agent...
docker-compose down
echo ✓ Medical Agent stopped
goto end

:restart
echo Restarting Medical Agent...
docker-compose restart
echo ✓ Medical Agent restarted
goto end

:logs
echo Showing logs (Ctrl+C to exit)...
docker-compose logs -f
goto end

:clean
echo Cleaning up Docker resources...
docker-compose down -v
docker system prune -f
echo ✓ Cleanup complete
goto end

:ingest
echo Running PDF ingestion inside container...
docker-compose exec medical-agent python ingest.py
echo ✓ Ingestion complete
goto end

:shell
echo Opening shell in container...
docker-compose exec medical-agent /bin/bash
goto end

:status
echo Container status:
docker-compose ps
goto end

:help
echo.
echo Usage: deploy.bat [command]
echo.
echo Commands:
echo   build       - Build the Docker image
echo   run         - Start the application
echo   run-ngrok   - Start with ngrok for public access
echo   stop        - Stop the application
echo   restart     - Restart the application
echo   logs        - View application logs
echo   clean       - Clean up Docker resources
echo   ingest      - Run PDF ingestion
echo   shell       - Open shell in container
echo   status      - Show container status
echo   help        - Show this help message
echo.
echo Examples:
echo   deploy.bat build
echo   deploy.bat run
echo   deploy.bat logs
goto end

:end
echo.

