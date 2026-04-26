from PIL import Image
import random
import os

# ==========================================
# CONFIGURATION
# ==========================================
# 1. Paste your full file path here
INPUT_IMAGE = r"C:\Users\Mihir\OneDrive\Documents\GitHub\Bingo-Image-Scrambler\Gender Reveal Bingo Card.png" 

# 2. Provide the coordinates for the ENTIRE 5x5 grid's bounding box
# Find the extreme top-left pixel of the top-left circle
GRID_TOP_LEFT_X = 97     
GRID_TOP_LEFT_Y = 564

# Find the extreme bottom-right pixel of the bottom-right circle
GRID_BOTTOM_RIGHT_X = 1336 
GRID_BOTTOM_RIGHT_Y = 1790 
# ==========================================

ROWS = 5
COLS = 5
FREE_SPACE_INDEX = 12 

def main():
    base_dir = os.path.dirname(INPUT_IMAGE)
    output_folder = os.path.join(base_dir, "scrambled_cards")
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    try:
        base_img = Image.open(INPUT_IMAGE)
    except FileNotFoundError:
        print(f"Error: Could not find the file at:\n{INPUT_IMAGE}\nPlease double-check the path.")
        return

    # Calculate exact cell dimensions based on the total grid size
    total_width = GRID_BOTTOM_RIGHT_X - GRID_TOP_LEFT_X
    total_height = GRID_BOTTOM_RIGHT_Y - GRID_TOP_LEFT_Y
    
    cell_width = total_width / COLS
    cell_height = total_height / ROWS

    print(f"Total grid size: {total_width}x{total_height} pixels.")
    print(f"Calculated cell size: {cell_width}x{cell_height} pixels.")
    print("Slicing original image...")
    
    cells = []
    # 1. Slice the grid into 25 mathematical squares
    for row in range(ROWS):
        for col in range(COLS):
            # We use float math to prevent pixel-drift, then convert to int for cropping
            left = int(GRID_TOP_LEFT_X + (col * cell_width))
            top = int(GRID_TOP_LEFT_Y + (row * cell_height))
            right = int(left + cell_width)
            bottom = int(top + cell_height)
            
            cell_img = base_img.crop((left, top, right, bottom))
            cells.append(cell_img)

    # 2. Extract the free space so it doesn't move
    free_space_img = cells.pop(FREE_SPACE_INDEX)
    standard_tiles = cells 

    while True:
        try:
            count = int(input("How many scrambled cards do you want to generate? "))
            if count > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a whole number.")

    print(f"Generating {count} unique variations...")

    for i in range(1, count + 1):
        random.shuffle(standard_tiles)
        
        # 3. Put the free space back in the middle
        current_card_tiles = standard_tiles[:FREE_SPACE_INDEX] + [free_space_img] + standard_tiles[FREE_SPACE_INDEX:]

        new_card = base_img.copy()

        # 4. Paste them back using the exact same calculated coordinates
        tile_index = 0
        for row in range(ROWS):
            for col in range(COLS):
                left = int(GRID_TOP_LEFT_X + (col * cell_width))
                top = int(GRID_TOP_LEFT_Y + (row * cell_height))
                
                new_card.paste(current_card_tiles[tile_index], (left, top))
                tile_index += 1

        output_path = os.path.join(output_folder, f"bingo_card_{i}.jpg")
        new_card.save(output_path, quality=100)

    print(f"\nSuccess! {count} scrambled cards have been saved to:\n{output_folder}")

if __name__ == "__main__":
    main()