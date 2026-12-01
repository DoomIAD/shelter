# Animal Shelter Management System

## Project Overview

This project is a web-based animal shelter management system built with Python, Flask, and SQLite.

The application provides a public-facing website where visitors can browse animals, submit adoption applications, view volunteer opportunities, and contact the shelter. It also includes an administrative dashboard for managing shelter information and reviewing submissions.

## Requirements

- Windows 10 or newer
- Python 3.11 or newer

All required Python packages are listed in `requirements.txt`.

## Setup Instructions

1. Extract the submitted project ZIP file.
2. Open PowerShell and navigate to the extracted project folder (the folder containing `main.py`).
3. Create a Python virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate the virtual environment:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell prevents script execution, run the following command and try activating again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```

5. Install the required packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Running the Application

From the project folder, with the virtual environment activated, run:

```powershell
python main.py
```

Open the local address displayed in the terminal in a web browser.

To stop the application, return to PowerShell and press `Ctrl+C`.

## Database

The project uses an SQLite database named `shelter.db`.

The submitted ZIP includes a database containing sample project data, allowing the application to be demonstrated without manually entering initial information.

The database contains information for:

- User accounts and roles
- Animals and their medical records
- Adoption applications
- Volunteer opportunities and shifts
- Volunteer applications
- Contact messages

**If starting with the included database:**

Use the administrator account below to access the administrative dashboard.

**If starting without an existing database:**

When `main.py` is first run, the application will initialize the database and prompt for the creation of an administrator account. Follow the prompts in the terminal to enter the administrator's name, email, and password.

## Administrator Account

The included database has a default administrator account:

| Field    | Credentials         |
| -------- | ------------------- |
| Email    | `admin@example.com` |
| Password | `12345678`          |

Log in through the website using these credentials. Once logged in, navigate to the **Administrator Account** link to access the dashboard.

## Using the Application

### Public Website

Visitors can:

- Browse available animals and view individual animal profiles.
- View animal medical information.
- Register for an account and log in.
- Submit adoption applications for available animals.
- Browse volunteer opportunities and available shifts.
- Apply for volunteer shifts.
- Submit messages through the contact page.

Some features, such as submitting adoption and volunteer applications, require a registered account.

### Administrator Dashboard

Administrators can:

- **Manage Animals:** Add, edit, and delete animal records, including images and medical information.
- **Adoption Applications:** View submitted applications and manage their review status.
- **Volunteer Applications:** View submitted volunteer applications and manage their review status.
- **Manage Users:** View, edit, and delete user accounts.
- **Volunteer Opportunities:** Create, edit, and delete volunteer opportunities and their associated shifts.
- **Contact Messages:** View messages submitted through the contact page, update their status, and delete them.

## Additional Notes

- The project is intended to run locally for demonstration purposes.
- Uploaded animal images are stored in `static/images/animals/`.
- The submitted project includes its configuration file and database.

## Free HTML Templates Used

Animal Listing Search Bar: https://www.w3schools.com/howto/howto_css_searchbar.asp
Website Navigation Bar: https://www.quackit.com/html/html_editors/scratchpad/?example=/html/templates/navbars/split_navbar
Animal Listing Filter: https://github.com/mmrahmanbappi/100-vanilla-javascript-projects/tree/main/10-ecommerce-business/073-product-filter-sort
Adoption/Volunteer Application: https://formbold.com/templates/address-form-template
Contact Us Form: https://formbold.com/templates/contact-form
Login/Registration UI: https://colorlib.com/wp/template/login-page-10/
