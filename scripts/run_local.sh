#!/bin/bash

# Emotion Detection App - Local Development Setup Script
# IBM AI Engineering Professional Certificate Final Project

set -e  # Exit on any error

echo "🚀 Setting up Emotion Detection App for local development..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Python 3.10+ is installed
check_python() {
    print_status "Checking Python version..."
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 10 ]; then
            print_success "Python $PYTHON_VERSION found ✓"
        else
            print_error "Python 3.10+ required, found $PYTHON_VERSION"
            exit 1
        fi
    else
        print_error "Python 3 not found. Please install Python 3.10+"
        exit 1
    fi
}

# Create virtual environment
create_venv() {
    print_status "Creating virtual environment..."
    if [ ! -d "venv" ]; then
        python3 -m venv venv
        print_success "Virtual environment created ✓"
    else
        print_warning "Virtual environment already exists"
    fi
}

# Activate virtual environment
activate_venv() {
    print_status "Activating virtual environment..."
    source venv/bin/activate
    print_success "Virtual environment activated ✓"
}

# Install dependencies
install_dependencies() {
    print_status "Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
    print_success "Dependencies installed ✓"
}

# Format code with black
format_code() {
    print_status "Formatting code with black..."
    black app/ tests/ --line-length 88
    print_success "Code formatted with black ✓"
}

# Sort imports with isort
sort_imports() {
    print_status "Sorting imports with isort..."
    isort app/ tests/ --profile black
    print_success "Imports sorted with isort ✓"
}

# Lint code with flake8
lint_code() {
    print_status "Linting code with flake8..."
    flake8 app/ tests/ --max-line-length=88 --extend-ignore=E203,W503
    print_success "Code linted with flake8 ✓"
}

# Run tests
run_tests() {
    print_status "Running tests..."
    pytest tests/ -v --cov=app --cov-report=term-missing --cov-report=html
    print_success "Tests completed ✓"
}

# Create .env file if it doesn't exist
create_env_file() {
    if [ ! -f ".env" ]; then
        print_status "Creating .env file..."
        cat > .env << EOF
# Flask Configuration
SECRET_KEY=dev-secret-key-change-in-production
FLASK_ENV=development
FLASK_DEBUG=True

# IBM Watson NLP Configuration (Optional)
# Uncomment and fill in your Watson credentials to use real API
# WATSON_URL=https://api.us-south.natural-language-understanding.watson.cloud.ibm.com/instances/YOUR_INSTANCE_ID
# WATSON_API_KEY=your_api_key_here

# Logging
LOG_LEVEL=INFO
EOF
        print_success ".env file created ✓"
        print_warning "Add your Watson credentials to .env file to use real API"
    else
        print_warning ".env file already exists"
    fi
}

# Create logs directory
create_logs_dir() {
    if [ ! -d "logs" ]; then
        print_status "Creating logs directory..."
        mkdir logs
        print_success "Logs directory created ✓"
    fi
}

# Start Flask application
start_app() {
    print_status "Starting Flask application..."
    print_success "🎉 Setup complete! Starting the application..."
    echo ""
    echo "📱 Open your browser and go to: http://localhost:5000"
    echo "🛑 Press Ctrl+C to stop the application"
    echo ""
    
    # Set Flask environment variables
    export FLASK_APP=app
    export FLASK_ENV=development
    export FLASK_DEBUG=1
    
    # Start the application
    python -m flask run --host=0.0.0.0 --port=5000
}

# Main execution
main() {
    echo "=========================================="
    echo "  Emotion Detection App Setup Script"
    echo "  IBM AI Engineering Certificate Project"
    echo "=========================================="
    echo ""
    
    check_python
    create_venv
    activate_venv
    install_dependencies
    format_code
    sort_imports
    lint_code
    run_tests
    create_env_file
    create_logs_dir
    start_app
}

# Run main function
main "$@"
