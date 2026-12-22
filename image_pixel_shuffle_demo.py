"""Reversible pixel-position shuffle for learning image processing.

This is obfuscation, NOT encryption. Do not use it to protect private images.
"""
from pathlib import Path
import random
from PIL import Image

def shuffled_image(source: Path, destination: Path, seed: str, decrypt: bool = False) -> None:
    with Image.open(source) as original:
        image = original.convert("RGB")
        pixels = list(image.getdata())
        order = list(range(len(pixels)))
        random.Random(seed).shuffle(order)

        output = [None] * len(pixels)
        if decrypt:
            for shuffled_index, original_index in enumerate(order):
                output[original_index] = pixels[shuffled_index]
        else:
            for shuffled_index, original_index in enumerate(order):
                output[shuffled_index] = pixels[original_index]

        result = Image.new("RGB", image.size)
        result.putdata(output)
        result.save(destination)

def main() -> None:
    mode = input("Choose shuffle or restore (s/r): ").strip().lower()
    if mode not in {"s", "r"}:
        print("Choose s or r.")
        return
    source = Path(input("Input image path: ").strip().strip('"')).expanduser()
    destination = Path(input("Output image path: ").strip().strip('"')).expanduser()
    seed = input("Enter the same demo key used for the other operation: ")
    try:
        shuffled_image(source, destination, seed, decrypt=(mode == "r"))
        print(f"Saved image to {destination}")
        print("Reminder: pixel shuffling is not secure encryption.")
    except (OSError, ValueError) as error:
        print(f"Image operation failed: {error}")

if __name__ == "__main__":
    main()
