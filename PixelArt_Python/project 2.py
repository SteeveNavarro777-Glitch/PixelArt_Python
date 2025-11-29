import random

def generate_art(rows, cols):
    symbols = ['*', '#', '@', '%', '&']
    for r in range(rows):
        line = ""
        for c in range(cols):
            line += random.choice(symbols) + " "
        print(line)

print("🎨 Welcome to PixelArt Generator!")
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
generate_art(rows, cols)