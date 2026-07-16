import random
import string

def generate_password(length):
    """Membuat kata sandi acak berdasarkan panjang yang diminta."""
    # Karakter yang digunakan: huruf kecil, huruf besar, angka, dan simbol
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Memilih karakter secara acak
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== Random Password Generator ===")
    
    while True:
        try:
            user_input = input("\nMasukkan panjang kata sandi (atau ketik 'q' untuk keluar): ")
            
            if user_input.lower() == 'q':
                print("Terima kasih telah menggunakan generator ini!")
                break
            
            length = int(user_input)
            
            if length < 4:
                print("Panjang minimal adalah 4 karakter agar aman.")
                continue
            
            password = generate_password(length)
            print(f"Kata sandi Anda: {password}")
            
        except ValueError:
            print("Input tidak valid. Harap masukkan angka atau 'q'.")

if __name__ == "__main__":
    main()
