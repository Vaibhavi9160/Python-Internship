# Contact Manager

A simple command-line contact manager written in Python. It supports adding, searching, updating, deleting, displaying, exporting, and backing up contacts.

## Features

- Add new contacts with name, phone, email, address, and group
- Validate phone numbers and email addresses
- Search contacts by name or phone
- Update existing contact details
- Delete contacts
- Display all saved contacts
- Export contact list to CSV
- Backup contacts to a JSON file
- Show basic statistics by group

## Files

- `contact_manager.py` - main contact manager implementation and CLI
- `test_contacts.py` - unit tests for contact manager functions
- `contacts.json` - default data file for storing contacts
- `contacts_backup.json` - backup file created by the app
- `contacts_export.csv` - exported contact CSV file

## Requirements

- Python 3.7+

## Usage

1. Open a terminal in the `Week 3` folder.
2. Run:
   ```bash
   python contact_manager.py
   ```
3. Choose an option from the menu.
4. Contacts are automatically saved to `contacts.json`.

## Running Tests

To run the unit tests:

```bash
python -m unittest test_contacts.py
```

## Notes

- If `contacts.json` does not exist, the app starts with an empty contact list.
- Backup saves the current contacts to `contacts_backup.json`.
- Export saves contacts to `contacts_export.csv`.
