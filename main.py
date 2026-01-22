from pathlib import Path
import requests
from bs4 import BeautifulSoup

# create a directory to save images
Path("images").mkdir(parents=True, exist_ok=True)

print("==== Welcome to the Image Scraper!====")
print("\n")

url = input("Enter the URL of the webpage to scrape images from: ")
print("\n")
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # find all the images tags
    images = soup.find_all('img')
    for img in images:
        img_src = img.get('src')
        if img_src:
            # save the image source URL
            try:
                image_req = requests.get(img_src)
            except requests.exceptions.MissingSchema:
                # handle relative URLs
                img_src = requests.compat.urljoin(url, img_src)
                image_req = requests.get(img_src)
            except requests.exceptions.RequestException as e:
                print(f"Error fetching image {img_src}: {e}")
                continue
            if image_req.status_code == 200:
                # save the image to a file
                img_name = img_src.split('/')[-1]
                with open(f'images/{img_name}', 'wb') as f:
                    f.write(image_req.content)
                print(f"Saving image as: {img_name}")
            else:
                print(f"Failed to download: {img_src}")



print("\n")
print("Image scraping completed. Find your images in the 'images' directory.")
print("==== Thank you for using the Image Scraper! ====")
