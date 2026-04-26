# Bingo Card Image Scrambler

This script takes a single Bingo card image and automatically generates **50 unique scrambled versions** of it. Every card has the same squares, just shuffled into a different order — so everyone at your event gets their own unique card. The **center "FREE" square never moves** — it always stays locked in the middle of every single card.

---

## What You Need Before Starting

1. **Python** installed on your computer
2. The **Pillow** image library installed (Install instructions below)
3. Your **Bingo card image** (a `.png` or `.jpg` file)
4. The **pixel coordinates** of your Bingo grid (explained in detail below)

---

## Step 1 — Install Python

If you have never used Python before, here is how to get it:

1. Open your web browser and go to **https://www.python.org/downloads/**
2. Click the big yellow **"Download Python"** button
3. Run the installer that downloads
4. **Important:** On the first screen of the installer, check the box that says **"Add Python to PATH"** before clicking Install
5. Click **"Install Now"** and wait for it to finish

To confirm Python installed correctly:
- Press the **Windows key**, type `cmd`, and press **Enter** to open a black Command Prompt window
- Type `python --version` and press **Enter**
- You should see something like `Python 3.12.0` printed back — if so, you are good to go

---

## Step 2 — Install the Pillow Library

Pillow is a free add-on for Python that lets it open and edit image files. You only need to install it once.

1. Open a Command Prompt window (press **Windows key**, type `cmd`, press **Enter**)
2. Type the following command exactly and press **Enter**:

```
pip install Pillow
```

3. Wait for it to finish — you will see a message like `Successfully installed Pillow`

---

## Step 3 — Find Your Image's File Path

The script needs to know where your Bingo card image is saved on your computer. This is called the **file path**.

**How to find it:**
1. Open **File Explorer** and navigate to your Bingo card image
2. Hold **Shift** and **right-click** on the image file
3. Click **"Copy as path"**
4. The path is now copied — it will look something like:
   ```
   C:\Users\YourName\Desktop\MyBingoCard.png
   ```

You will paste this into the script in Step 5.

---

## Step 4 — Find the Grid Coordinates Using Microsoft Paint

This is the most important setup step. The script needs to know exactly where the 5x5 grid of squares starts and ends on your image, measured in **pixels**. You need two points:

- **Top-left corner** of the top-left square in the grid
- **Bottom-right corner** of the bottom-right square in the grid

**How to find these coordinates using Microsoft Paint:**

1. Right-click your Bingo card image and choose **"Open with" → "Paint"**
2. Make the window large so you can see the image clearly
3. Look at the **very bottom of the Paint window** — you will see a small display that shows coordinates like `123, 456px` as you move your mouse. This updates in real time as your cursor moves over the image.
4. Slowly move your mouse to the **extreme top-left pixel** of the first square in the grid (the very top-left corner of that cell)
5. Watch the coordinate display at the bottom — write down those two numbers. The first number is your `GRID_TOP_LEFT_X` and the second is your `GRID_TOP_LEFT_Y`
6. Now move your mouse to the **extreme bottom-right pixel** of the last square in the grid (the very bottom-right corner of the bottom-right cell)
7. Write down those two numbers. The first is your `GRID_BOTTOM_RIGHT_X` and the second is your `GRID_BOTTOM_RIGHT_Y`

**Tips for accuracy:**
- Zoom in using the zoom slider at the bottom-right of Paint to get a more precise reading
- You want the outermost edge of the grid border, not the inside of the squares
- Getting these numbers close (within a few pixels) is fine — the script divides the space evenly

---

## Step 5 — Edit the Script

Open the script file (`Bingo Image Scrambler.py`) in any text editor. Notepad works fine:

1. Right-click the `.py` file
2. Choose **"Open with" → "Notepad"**

Find the **CONFIGURATION** section near the top. It looks like this:

```python
# ==========================================
# CONFIGURATION
# ==========================================
# 1. Paste your full file path here
INPUT_IMAGE = r"C:\Users\Mihir\OneDrive\Desktop\Bingo\Gender Reveal Bingo Card.png"

# 2. Provide the coordinates for the ENTIRE 5x5 grid's bounding box
GRID_TOP_LEFT_X = 97
GRID_TOP_LEFT_Y = 564

GRID_BOTTOM_RIGHT_X = 1336
GRID_BOTTOM_RIGHT_Y = 1790
# ==========================================
```

**Make these three changes:**

**Change 1 — Your image path:**
Replace everything inside the quotes with the path you copied in Step 3. Keep the `r` before the opening quote — that is important. Example:
```python
INPUT_IMAGE = r"C:\Users\YourName\Desktop\MyBingoCard.png"
```

**Change 2 — Top-left coordinates:**
Replace the numbers with the coordinates you found in Step 4:
```python
GRID_TOP_LEFT_X = 97       # replace 97 with your number
GRID_TOP_LEFT_Y = 564      # replace 564 with your number
```

**Change 3 — Bottom-right coordinates:**
```python
GRID_BOTTOM_RIGHT_X = 1336   # replace 1336 with your number
GRID_BOTTOM_RIGHT_Y = 1790   # replace 1790 with your number
```

Save the file when you are done (press **Ctrl + S** in Notepad).

---

## Step 6 — Run the Script

1. Open a Command Prompt window (press **Windows key**, type `cmd`, press **Enter**)
2. Navigate to the folder where the script is saved. For example, if it is on your Desktop, type:
   ```
   cd Desktop
   ```
   Or if it is in a specific folder, type the full path:
   ```
   cd "C:\Users\YourName\Desktop\Bingo"
   ```
3. Run the script by typing:
   ```
   python "Bingo Image Scrambler.py"
   ```
4. Press **Enter**

You will see messages printed in the window as it works. The script will first calculate the grid, then ask you how many cards you want:
```
Total grid size: 1239x1226 pixels.
Calculated cell size: 247.8x245.2 pixels.
Slicing original image...
How many scrambled cards do you want to generate?
```

Type a number and press **Enter**. The script will then generate your cards:
```
Generating 30 unique variations...

Success! 30 scrambled cards have been saved to:
C:\Users\YourName\Desktop\Bingo\scrambled_cards
```

---

## Step 7 — Find Your Output Files

Once the script finishes, a new folder called **`scrambled_cards`** will be created in the same folder as your original image. Inside it you will find one file per card, named:

```
bingo_card_1.jpg
bingo_card_2.jpg
bingo_card_3.jpg
...
bingo_card_50.jpg
```

Each one is a unique scrambled version of your original card, ready to print or share.

---

## Important Notes

- **The FREE space never moves.** The center square (position 3 across, 3 down) is locked in place on every single generated card. Only the other 24 squares are shuffled.
- **Your original image is never modified.** The script only reads your original file — all 50 new cards are saved separately in the `scrambled_cards` folder.
- The output cards are saved as high-quality `.jpg` files.
- If you run the script a second time, it will overwrite the previous 50 cards in the `scrambled_cards` folder with 50 newly shuffled ones.

---

## Troubleshooting

**"Could not find the file" error:**
Double-check your `INPUT_IMAGE` path. Make sure the file extension (`.png` or `.jpg`) matches exactly, including capitalization.

**"pip is not recognized" error:**
Python may not have been added to PATH during install. Re-run the Python installer, choose "Modify", and make sure "Add Python to environment variables" is checked.

**The squares look slightly off or misaligned in the output:**
Your grid coordinates might be off by a few pixels. Re-open your image in Paint and try to get more precise corner coordinates, especially making sure you are at the very outermost edge of the grid border.

**The FREE square is not in the center of the original card:**
This script is designed for standard 5x5 Bingo cards where the free space is the exact center tile (row 3, column 3). If your card has the free space in a different position, the script would need to be modified.

---

## License

This project is free and open source. Use it, share it, and modify it however you like. Credits are appreciated!
