import os
from PIL import Image

def process_image_batch(source_folder, dest_folder, prefix):
    # Create the destination folder if it doesn't exist
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)
        
    # Get all files from the source folder
    files = [f for f in os.listdir(source_folder) if os.path.isfile(os.path.join(source_folder, f))]
    counter = 1
    
    for filename in files:
        try:
            img_path = os.path.join(source_folder, filename)
            with Image.open(img_path) as img:
                # Convert to RGB for JPG saving
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                # Resize for fast web loading
                img.thumbnail((800, 800))
                
                # Name it properly (e.g., full1.jpg or small1.jpg)
                new_filename = f"{prefix}{counter}.jpg"
                new_filepath = os.path.join(dest_folder, new_filename)
                
                # Save optimized
                img.save(new_filepath, "JPEG", optimize=True, quality=85)
                print(f"Saved: {new_filename} inside {dest_folder}")
                
                counter += 1
        except Exception as e:
            print(f"Skipping {filename}: Not a valid image or error occurred.")

# ==========================================
# 🛑 UPDATE THESE 4 PATHS BEFORE RUNNING 🛑
# ==========================================

# 1. Where are your ORIGINAL, unprocessed images sitting right now?
original_full_skins_folder = "C:\\Users\\sefa.ephraim\\Desktop\\full lenght laptop stickers"
original_small_decals_folder = "C:\\Users\\sefa.ephraim\\Desktop\\available stickers"

# 2. Where is your styker-website folder located? 
# This will automatically create the 'full' and 'small' folders inside it.
website_full_folder = "images/full"
website_small_folder = "images/small"

# Run the process for the big skins
print("Processing Full Length Skins...")
process_image_batch(original_full_skins_folder, website_full_folder, "full")

# Run the process for the small decals
print("\nProcessing Tiny Decals...")
process_image_batch(original_small_decals_folder, website_small_folder, "small")

print("\nDone! Refresh your index.html file in the browser.")