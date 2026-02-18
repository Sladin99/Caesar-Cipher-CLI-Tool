class CaesarCipher:
    def __init__(self):
        """Initialize the Caesar Cipher."""
        pass

    def encrypt(self, text: str, shift: int) -> str:
        """
        Encrypts the input text using Caesar Cipher with the given shift.
        
        Args:
            text (str): The text to encrypt.
            shift (int): The number of positions to shift.
            
        Returns:
            str: The encrypted text.
        """
        result = []
        # Normalize shift to be within 0-25
        shift = shift % 26
        
        for char in text:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                # (char_code - start_code + shift) % 26 + start_code
                encrypted_char = chr((ord(char) - start + shift) % 26 + start)
                result.append(encrypted_char)
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return "".join(result)

    def decrypt(self, text: str, shift: int) -> str:
        """
        Decrypts the input text using Caesar Cipher with the given shift.
        
        Args:
            text (str): The text to decrypt.
            shift (int): The original shift used for encryption.
            
        Returns:
            str: The decrypted text.
        """
        # Decryption is just encryption with a negative shift
        return self.encrypt(text, -shift)
