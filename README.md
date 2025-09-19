# Payroll Program

**Author:** Thinh Dinh  
**Start Date:** 8/18/2025

## Overview

This Python program manages employee payroll information. It uses MongoDB to store employee data and generates payroll reports in `payroll_report.txt` each time payroll is calculated.

## Features

- Add, remove, update, and view employees
- Calculate payroll based on daily rate or commission
- Stores employee data in MongoDB
- Prepends each payroll report to `payroll_report.txt` for historical tracking

## Getting Started

1. Start MongoDB on port 27018:
   ```
   mongod --port 27018
   ```
2. In a separate terminal, run the program:
   ```
   python3 Payroll_program.py
   ```
3. Follow the menu prompts to manage employees and calculate payroll.

## Database Info

- **MongoDB Version:** 6.0.25
- **Build Info:**
  - OpenSSL: 1.1.1f
  - Architecture: x86_64
  - Distribution: ubuntu2004

For more details, run:

```
mongod --version
```

This program uses Mongodb localhost, if there is an error with Mongodb, try these fixes:

- changing the port for mongod
- removes lock file for mongod
