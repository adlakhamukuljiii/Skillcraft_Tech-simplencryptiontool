from PIL import Image
import numpy as np

def swap_pixels(img_array):
    # Swap every pair of adjacent pixels in each row
    for row in img_array:
        for i in range(0, len(row)-1, 2):
            row[i], row[i+1] = row[i+1], row[i]
    return img_array

def math_operation(img_array, key=50):
    # Add a key value to each pixel, wrap around at 255
    return (img_array + key) % 256

def encrypt_image(input_path, output_path, method='swap', key=50):
    img = Image.open(input_path)
    img_array = np.array(img)
    if method == 'swap':
        encrypted_array = swap_pixels(img_array.copy())
    elif method == 'math':
        encrypted_array = math_operation(img_array.copy(), key)
    else:
        raise ValueError('Unknown method')
    encrypted_img = Image.fromarray(encrypted_array.astype('uint8'))
    encrypted_img.save(output_path)
    print(f'Image encrypted and saved to {output_path}')

def decrypt_image(input_path, output_path, method='swap', key=50):
    img = Image.open(input_path)
    img_array = np.array(img)
    if method == 'swap':
        decrypted_array = swap_pixels(img_array.copy())  # swap again to restore
    elif method == 'math':
        decrypted_array = math_operation(img_array.copy(), 256-key)  # reverse operation
    else:
        raise ValueError('Unknown method')
    decrypted_img = Image.fromarray(decrypted_array.astype('uint8'))
    decrypted_img.save(output_path)
    print(f'Image decrypted and saved to {output_path}')

if __name__ == "__main__":
    print("Simple Image Encryption Tool")
    op = input("Encrypt or Decrypt (e/d): ").lower()
    input_path = input("Input image path: ")
    output_path = input("Output image path: ")
    method = input("Method (swap/math): ").lower()
    key = 50
    if method == 'math':
        key = int(input("Key value (integer 0-255): "))
    if op == 'e':
        encrypt_image(input_path, output_path, method, key)
    elif op == 'd':
        decrypt_image(input_path, output_path, method, key)
    else:
        print("Invalid operation.")
