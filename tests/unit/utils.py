# utils.py

import logging
import os
import pandas as pd

def load_data(file_path: str, separator: str = ',') -> pd.DataFrame:
    """Loads a CSV file into a pandas DataFrame.

    Args:
    file_path (str): The path to the CSV file.
    separator (str): The separator used in the CSV file (default is ',').

    Returns:
    pd.DataFrame: The loaded DataFrame.
    """
    try:
        return pd.read_csv(file_path, sep=separator)
    except FileNotFoundError:
        logging.error(f"Error: The file '{file_path}' was not found.")
        raise
    except pd.errors.EmptyDataError:
        logging.error(f"Error: The file '{file_path}' is empty.")
        raise

def save_model(model, model_path: str):
    """Saves a model to a file.

    Args:
    model: The model to save.
    model_path (str): The path where the model will be saved.
    """
    if not os.path.exists(os.path.dirname(model_path)):
        os.makedirs(os.path.dirname(model_path))
    model.save(model_path)

def load_model(model_path: str) -> object:
    """Loads a model from a file.

    Args:
    model_path (str): The path to the model.

    Returns:
    object: The loaded model.
    """
    return tf.keras.models.load_model(model_path)