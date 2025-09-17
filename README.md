# Tkinter Password Manager

A simple desktop password manager built with Python and Tkinter. It generates strong passwords and saves site credentials to a local file.

## Features
- Generate random passwords with letters, numbers, and symbols
- Confirm before writing to disk
- Save entries to a local `credentials.txt` file
- Minimal, single window UI
- Graceful handling for missing logo image

## Screenshots
<img width="444" height="494" alt="image" src="https://github.com/user-attachments/assets/bebb39c2-7e70-43e3-a164-071f98a661ce" />
<img width="441" height="497" alt="image" src="https://github.com/user-attachments/assets/3eab1f19-11cb-4119-ab64-9c871751b479" />



## Getting Started

### Prerequisites
- Python 3.8 or newer
- Tkinter (included with standard Python on most platforms)

### Run locally
1. Clone the repository:
   ```bash
   git clone https://github.com/JudeVdByl/Password-Manager.git
   cd Password-Manager
   ```
2. Make sure `logo.png` is in the project folder. If you do not have a logo, the app will still open with a text header.
3. Run the app:
   ```bash
   python main.py
   ```

## Usage
1. Enter the Website and Email or Username.
2. Click Generate Password to create a strong password.
3. Click Add. Review the confirmation dialog and click OK to save.
4. On success, the entry is appended to `credentials.txt` in the same folder.

## Project Structure
```
.
├── main.py
├── logo.png
├── README.md
└── .gitignore
```

## Security Notes
- Do not commit `credentials.txt`. It is ignored by `.gitignore` by default.
- This demo writes plaintext credentials to a local file for simplicity.
- For real use, consider:
  - Encrypting stored credentials
  - Masking the password input field
  - Using a secure keystore or database

## Known Issues
- `credentials.txt` will be created next to `main.py` on first save.
- If you cancel the save dialog, no file write occurs.

## Roadmap
- Search and autofill for saved sites
- Password strength meter
- Encrypted storage
- Packaged installer

## License
MIT
