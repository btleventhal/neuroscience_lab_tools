import os
import subprocess

# define acceptable file types to be horizontally flipped
acceptable_image_types = ['.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.heic', '.avif']

# define function to horizontally flip images that are an acceptable fil type
def flip_images(dir_path):
    for item in os.listdir(dir_path):
        if os.path.isfile(os.path.join(dir_path, item)):
            base, ext = os.path.splitext(item)
            ext = ext.lower()
            if ext in acceptable_image_types:
                flipped_path = os.path.join(dir_path, base + '_flipped' + ext)
                cmd = ['ffmpeg', '-i', os.path.join(dir_path, item), '-vf', 'hflip', flipped_path]
                try:
                    subprocess.run(cmd, check = True)
                except subprocess.CalledProcessError:
                    print('An error occurred while trying to flip the image')
            else:
                print(f'Skipped {item}: Not a supported image format')

if __name__ == '__main__':
    path = input('Input directory path containing images you want flipped: ')
    if os.path.isdir(path):
        flip_images(path)
