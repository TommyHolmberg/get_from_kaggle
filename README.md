# Kaggle Dataset Downloader

A simple Python script to download datasets from Kaggle using the `kagglehub` library.

## Features

- Automatically installs required dependencies if not present
- Accepts either a full Kaggle dataset URL or just the user/repo identifier
- Downloads the latest version of the specified dataset

## Usage

Run the script from the command line with a Kaggle dataset identifier:

```bash
python get_from_kaggle.py <identifier>
```

Where `<identifier>` can be:

- A full Kaggle URL: `https://www.kaggle.com/datasets/user/repo`
- Just the user/repo: `user/repo`

## Examples

Download a dataset using the full URL:

```bash
python get_from_kaggle.py "https://www.kaggle.com/datasets/psewmuthu/emotion-video-facial-landmarks"
```

Download a dataset using user/repo:

```bash
python get_from_kaggle.py "psewmuthu/emotion-video-facial-landmarks"
```

## Requirements

- Python 3.6+
- Internet connection for downloading datasets
- Kaggle account (for accessing private datasets, if needed)

The script will automatically install `kagglehub` and its dependencies from `requirements.txt` if not already installed.

## Output

The script will print the path to the downloaded dataset files.
