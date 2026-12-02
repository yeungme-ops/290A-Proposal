"""Download the malaria cell images (about 340 MB) from Kaggle with kagglehub.

Run once:   python get_data.py
Or in a notebook:   from get_data import get_data
The images are stored in kagglehub's cache folder, so they are never committed to the repo.
Kaggle page: https://www.kaggle.com/datasets/iarunava/cell-images-for-detecting-malaria
"""
import kagglehub


def get_data():
    path = kagglehub.dataset_download("iarunava/cell-images-for-detecting-malaria")
    return path


if __name__ == "__main__":
    print("Data folder:", get_data())
