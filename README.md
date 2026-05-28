# Recipe API Lookup CLI

A terminal-based Python application that searches TheMealDB API for recipes and displays detailed meal information in a clean interactive interface.

This project demonstrates:
- API integration
- JSON parsing
- Interactive CLI application design
- Pagination and navigation systems
- Defensive error handling
- Modular Python application structure

---

# Features

## Recipe Search
- Search recipes by meal name
- View matching results with pagination
- Random recipe selection option
- Interactive navigation menus

## Recipe Details
- Display recipe category and region
- Formatted ingredient and measurement columns
- Wrapped cooking instructions for readability
- Clean terminal-based presentation

## Error Handling
- Timeout handling
- HTTP error handling
- Connection error handling
- Graceful invalid input handling

---

# Technologies Used

- Python
- requests
- REST APIs
- JSON
- Terminal/CLI applications

---

# Screenshots

## Main Screen

![Main Screen](screenshots/main-screen.png)

---

## Search Results

![Search Results](screenshots/search-results.png)

---

## Recipe Details

![Recipe Details](screenshots/recipe-detail.png)

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOURUSERNAME/recipe-api-lookup-cli.git
cd recipe-api-lookup-cli
```

Create and activate a virtual environment:

```bash
python -m venv .venv

# Windows PowerShell
.venv/Scripts/Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Usage

Run the application:

```bash
python recipe_lookup.py
```

Search for recipes by meal name and browse results interactively.

---

# Project Structure

```text
recipe-api-lookup-cli/
│
├── recipe_lookup.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

---

# Project Purpose

This project was built to practice and demonstrate:
- Real-world API integration
- Interactive terminal application development
- Python program organization and modularity
- User input validation and navigation flow
- Clean CLI formatting and presentation
- Reusable project structure with virtual environments and dependency management