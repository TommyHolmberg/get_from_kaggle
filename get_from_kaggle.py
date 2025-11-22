import subprocess
import sys

try:
    import kagglehub
except ImportError:
    print("kagglehub not found. Installing requirements...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    import kagglehub

import argparse

def parse_kaggle_identifier(identifier):
    """
    Parse the Kaggle identifier. It can be a full URL or user/repo format.
    Returns user/repo string.
    """
    if identifier.startswith("https://www.kaggle.com/datasets/"):
        # Remove the prefix and get user/repo
        parts = identifier.replace("https://www.kaggle.com/datasets/", "").split("/")
        if len(parts) >= 2:
            return "/".join(parts[:2])
        else:
            raise ValueError("Invalid Kaggle URL format")
    else:
        # Assume it's already user/repo
        return identifier

def main():
    parser = argparse.ArgumentParser(description="Download a dataset from Kaggle.")
    parser.add_argument("identifier", help="Kaggle dataset identifier: either full URL or user/repo")
    args = parser.parse_args()

    dataset_id = parse_kaggle_identifier(args.identifier)

    # Download latest version
    path = kagglehub.dataset_download(dataset_id)

    print("Path to dataset files:", path)

if __name__ == "__main__":
    main()