from flip_cam2_cam3 import flip_images
import streamlit as st
import os

 # define a function to see if directory contains valid image formates
def has_valid_images(file_path: str) -> bool:
    acceptable_image_types = ['.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.heic', '.avif']
    if not os.path.isdir(file_path):
        return False
    elif len(os.listdir(file_path)) == 0:
        return False
    for elem in os.listdir(file_path):
        if os.path.isfile(os.path.join(file_path, elem)):
            base, ext = os.path.splitext(elem)
            ext = ext.lower()
            if ext in acceptable_image_types:
                return True
    return False

st.title('Horizontal Flipping for Image Files')
flip_dir = st.text_input('Input directory path containing images you want flipped', placeholder = '/Users/bradley/Documents/dlc_headfixed/').strip()

if st.button('Flip Images'):
    if flip_dir:
        if has_valid_images(flip_dir):
            flip_images(flip_dir)
            st.success('Successfully flipped images')
        else:
            st.error('No valid images found')
    else:
        st.error('Please enter a directory path')