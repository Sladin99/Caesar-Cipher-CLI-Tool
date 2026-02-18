# Caesar-Cipher-CLI-Tool
A flexible Python-based implementation of the Caesar Cipher, featuring both an interactive terminal mode and a powerful Command Line Interface (CLI) for direct text and file processing.
 FeaturesTwo Modes of Operation: 
 Choose between a guided Interactive Mode or a fast CLI Mode.
 File Support: Encrypt or decrypt entire .txt files with automatic output naming.
 Case Sensitivity: Maintains the original casing (uppercase/lowercase) of your messages.
 Character Preservation: Safely ignores spaces, numbers, and special symbols while shifting letters.
 Smart Wrapping: Handles large shift integers using modulo arithmetic ($shift \pmod{26}$).
 
 🛠️ Installation
Clone the repository:

Bash
git clone https://github.com/yourusername/caesar-cipher-tool.git
Navigate to the directory:

Bash
cd caesar-cipher-tool

📖 Usage
1. Interactive Mode
Simply run the script without arguments to start the guided wizard:

Bash
python main.py

2. Command Line Interface (CLI)
For quick operations, use flags to process text immediately:

Encrypt Text:

Bash
python main.py --encrypt "Hello World" --shift 5
Decrypt Text:

Bash
python main.py --decrypt "Mjqqt Btwqi" --shift 5

3. File Processing
Process external files by providing a path and a mode:

Bash
python main.py --file secret.txt --mode encrypt --shift 7

How It Works

The core logic uses ASCII value shifts. For any character, we determine its starting position (A=65 or a=97), convert the character to a 0-25 index, apply the shift, and wrap around using:
text{new\_char} = ((char\_code - start) + shift) \pmod{26} + start This ensures that a shift of 1 on 'z' correctly returns 'a'.

python main.py --file secret.txt --mode encrypt --shift 7

Note: This will automatically generate a file named secret.txt.enc.
