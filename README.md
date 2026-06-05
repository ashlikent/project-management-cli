# Project Management CLI

## Overview

A Python command-line application for managing Users, Projects, and Tasks.

## Features

- Create Users
- Create Projects
- Create Tasks
- View Data
- Save Data to JSON

## Relationships

- A User can have many Projects
- A Project belongs to a User
- A Project can have many Tasks
- A Task belongs to a Project

## Technologies Used

- Python
- JSON
- Object-Oriented Programming
- Pipenv
- Colorama
- Pytest

## Run the Application

```bash
pipenv run python main.py
```

## Run Tests

```bash
pipenv run pytest
```