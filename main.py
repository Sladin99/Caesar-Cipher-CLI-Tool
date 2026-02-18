import argparse
import sys
import os
from cipher import CaesarCipher
from art import LOGO, GAME_OVER

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def interactive_mode():
    print(LOGO)
    cipher = CaesarCipher()
    
    while True:
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
        if direction not in ['encode', 'decode']:
            print("Invalid input. Please type 'encode' or 'decode'.")
            continue
            
        text = input("Type your message:\n")
        try:
            shift = int(input("Type the shift number:\n"))
        except ValueError:
            print("Shift must be a number.")
            continue
            
        if direction == 'encode':
            result = cipher.encrypt(text, shift)
            print(f"Here's the encoded result: {result}")
        else:
            result = cipher.decrypt(text, shift)
            print(f"Here's the decoded result: {result}")
            
        restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
        if restart == 'no':
            print(GAME_OVER)
            break

def process_file(file_path, shift, mode, cipher):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if mode == 'encrypt':
            result = cipher.encrypt(content, shift)
            output_path = file_path + ".enc"
        else:
            result = cipher.decrypt(content, shift)
            if file_path.endswith(".enc"):
                output_path = file_path[:-4] + ".dec"
            else:
                output_path = file_path + ".dec"
                
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
            
        print(f"Success! {mode.title()}ed file saved to: {output_path}")
        
    except Exception as e:
        print(f"An error occurred processing the file: {e}")

def main():
    parser = argparse.ArgumentParser(description="Awesome Caesar Cipher Tool")
    parser.add_argument("-e", "--encrypt", help="Text to encrypt")
    parser.add_argument("-d", "--decrypt", help="Text to decrypt")
    parser.add_argument("-f", "--file", help="Path to file to process")
    parser.add_argument("-s", "--shift", type=int, help="Shift number")
    parser.add_argument("--mode", choices=['encrypt', 'decrypt'], help="Mode for file processing")
    
    args = parser.parse_args()
    
    # If no arguments provided, switch to interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
        return

    cipher = CaesarCipher()

    # CLI Mode logic
    if args.file:
        if not args.shift:
            print("Error: Shift is required for file processing. Use --shift <number>")
            return
        if not args.mode:
            print("Error: Mode is required for file processing. Use --mode encrypt or --mode decrypt")
            return
        process_file(args.file, args.shift, args.mode, cipher)
        
    elif args.encrypt:
        if not args.shift:
            print("Error: Shift is required. Use --shift <number> or default to 0")
            return
        print(cipher.encrypt(args.encrypt, args.shift))
        
    elif args.decrypt:
        if not args.shift:
            print("Error: Shift is required. Use --shift <number>")
            return
        print(cipher.decrypt(args.decrypt, args.shift))
        
    else:
        # Fallback if args provided but didn't match main actions (e.g. just --shift)
        parser.print_help()

if __name__ == "__main__":
    main()
