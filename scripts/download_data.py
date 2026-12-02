from pathlib import Path
from urllib.request import urlretrieve

# Determine the project root independently of the current working directory.
ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "data/raw/campaign_data.csv": "https://gist.github.com/Vs8th/73045f9fe675f43ef7e63ab56f1c08bd/raw/campaign_data.csv",
    "data/reference/marketing_campaigns.txt": "https://gist.github.com/Vs8th/2d55f7828343a0b5e570b47552c3affe/raw/marketing_campaigns.txt",
    "data/reference/cor_platform.txt": "https://gist.github.com/Vs8th/ff57611e607f407b186805ae15b08f1c/raw/cor_platform.txt",
}
if __name__ == "__main__":
    for name, url in FILES.items():
        path = ROOT / name
        # Create the destination directory before downloading the file.
        path.parent.mkdir(parents=True, exist_ok=True)
        # Download the source data and reference files from the URLs in the assignment.
        urlretrieve(url, path)
        print(path)
