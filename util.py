import os
import pickle
import numpy as np

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import face_recognition


def setup_theme(root: tk.Tk):
    style = ttk.Style(root)
    try:
        style.theme_use('clam')
    except Exception:
        pass

    style.configure('TFrame', background='#0f172a')
    style.configure('Header.TLabel', background='#0f172a', foreground='#e2e8f0',
                    font=('Segoe UI Semibold', 18))
    style.configure('Title.TLabel', background='#0f172a', foreground='#e2e8f0',
                    font=('Segoe UI Semibold', 22))
    style.configure('Body.TLabel', background='#0f172a', foreground='#cbd5e1',
                    font=('Segoe UI', 11))
    style.configure('TButton', font=('Segoe UI Semibold', 12))
    style.map('TButton',
              foreground=[('active', '#0f172a')],
              background=[('active', '#e2e8f0')])


def get_button(window, text, color, command, fg='white'):
    btn = ttk.Button(window, text=text.title(), command=command)
    return btn


def get_img_label(window):
    label = ttk.Label(window)
    label.grid(row=0, column=0)
    return label


def get_text_label(window, text):
    label = ttk.Label(window, text=text, style='Body.TLabel')
    return label


def get_entry_text(window):
    inputtxt = tk.Text(window,
                       height=2,
                       width=15, font=("Segoe UI", 16))
    return inputtxt


def msg_box(title, description):
    messagebox.showinfo(title, description)


def recognize(img, db_path, tolerance=0.6):
    """
    Improved recognition function that uses multiple face angles for better accuracy
    """
    embeddings_unknown = face_recognition.face_encodings(img)
    if len(embeddings_unknown) == 0:
        return 'no_persons_found'
    else:
        embeddings_unknown = embeddings_unknown[0]

    db_dir = sorted(os.listdir(db_path))
    
    best_match_name = 'unknown_person'
    best_match_distance = float('inf')
    
    for filename in db_dir:
        if not filename.endswith('.pickle'):
            continue
            
        path_ = os.path.join(db_path, filename)
        
        try:
            with open(path_, 'rb') as file:
                stored_data = pickle.load(file)
            
            # Handle both old format (single embedding) and new format (list of embeddings)
            if isinstance(stored_data, list):
                # New format: list of embeddings for multiple angles
                embeddings_list = stored_data
            else:
                # Old format: single embedding
                embeddings_list = [stored_data]
            
            # Calculate distances to all stored embeddings for this person
            distances = face_recognition.face_distance(embeddings_list, embeddings_unknown)
            min_distance = np.min(distances)
            
            # If this is the best match so far, update
            if min_distance < best_match_distance:
                best_match_distance = min_distance
                best_match_name = filename[:-7]  # Remove .pickle extension
                
        except Exception as e:
            print(f"Error loading {filename}: {e}")
            continue
    
    # Check if the best match is within tolerance
    if best_match_distance <= tolerance:
        return best_match_name
    else:
        return 'unknown_person'


def save_multiple_embeddings(embeddings_list, name, db_path):
    """
    Save multiple face embeddings for a person to improve recognition accuracy
    """
    file_path = os.path.join(db_path, f'{name}.pickle')
    
    # If file exists, load existing embeddings and add new ones
    if os.path.exists(file_path):
        try:
            with open(file_path, 'rb') as file:
                existing_embeddings = pickle.load(file)
            
            if isinstance(existing_embeddings, list):
                # Merge with existing embeddings
                all_embeddings = existing_embeddings + embeddings_list
            else:
                # Convert single embedding to list and add new ones
                all_embeddings = [existing_embeddings] + embeddings_list
        except:
            all_embeddings = embeddings_list
    else:
        all_embeddings = embeddings_list
    
    # Save all embeddings
    with open(file_path, 'wb') as file:
        pickle.dump(all_embeddings, file)
    
    return len(all_embeddings)

