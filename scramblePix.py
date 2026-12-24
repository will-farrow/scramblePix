"""
This python file will take an image as an argument from the user.
It will then randomize the locations of all the pixels in the image.
Handles one file at a time, supporting RGB and not RGBA.
More features may be added in the future, such as batch processing and out-of-directory processing.

Written by Will Farrow in December 2026 for Python 3.15.0
Written without the use of AI tools for educational and demonstration purposes.

Bug-tracking:
- Opens .jpg as .png for internal processing, will probably try to save as .png

"""

#import array as arr
import numpy as np
from PIL import Image
from colorama import Fore, Style

def validateFile(fName):
    #this function needs to check that this is a valid file name, that the file exists, and that it is a png or jpg
    return True

def randomize(fName):
    img = Image.open(fName)
    imgPx = img.load()

    width, height = img.size

    imgList = []

    for y in range(height):
        row = []

        for x in range(width):
            px = imgPx[x, y]
            row.append(px)
    
        imgList.append(row)

    arr = np.array(imgList, dtype=np.uint8)

    #Will overwrite recreated.png each run. Perhaps we should consider adding some type of key to make unique images everytime?
    imgRe = Image.fromarray(arr)
    imgRe.save('recreated.png')

    return

def main():
    print("\ninit message\n")

    fName = input("Input the name of a .png or .jpg to randomize the locations of its pixels: ").strip(" ")
    
    valid = validateFile(fName)
    if valid is False:
        print("Invalid filename.\n")
        return

    print("\nValid filename", Fore.GREEN + fName, Style.RESET_ALL + "recognized. Processing...")

    randomize(fName)

    print("\nThis is only a test")
    return

    """
    try:
        img



        print("\nThis is only a test")
        
        return
    except FileNotFoundError:
        print()
        input(Fore.RED + "Error!", Style.RESET_ALL + " File not found. Press Enter to acknowledge.")
        print()
        return
        """


main()   
#if __name__ == "__main__":
#    main()