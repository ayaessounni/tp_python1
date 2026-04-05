import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings()

print("=== TEST 1 : GET Request ===")
url = "https://www.example.com"

try:
    response = requests.get(url, verify=False)

    print("Status code:", response.status_code)
    print("Success" if response.status_code == 200 else "Error")

except Exception as e:
    print("Erreur:", e)


# ===== TEST 2 : CONTENT =====
print("\n=== TEST 2 : Content ===")
try:
    print(response.text[:200])
except:
    print("Impossible d'afficher le contenu")


# ===== TEST 3 : POST Request =====
print("\n=== TEST 3 : POST Request ===")

try:
    data = {
        "name": "Salah",
        "message": "Hello!"
    }

    response_post = requests.post(
        "https://httpbin.org/post",
        json=data,
        verify=False
    )

    print("Status:", response_post.status_code)
    print("Response JSON:")
    print(response_post.json())

except Exception as e:
    print("Erreur POST:", e)


# ===== TEST 4 : ERROR HANDLING =====
print("\n=== TEST 4 : Error Handling ===")

try:
    bad_response = requests.get(
        "https://httpbin.org/status/404",
        verify=False
    )

    if bad_response.status_code != 200:
        print("Erreur HTTP:", bad_response.status_code)

except Exception as e:
    print("Erreur:", e)


# ===== TEST 5 : TIMEOUT =====
print("\n=== TEST 5 : Timeout ===")
try:
    response_timeout = requests.get(
        "https://httpbin.org/delay/5",
        timeout=2,
        verify=False
    )
    print("Request réussi:", response_timeout.status_code)

except requests.exceptions.Timeout:
    print("Timeout détecté !")

except Exception as e:
    print("Erreur:", e)


# ===== TEST 6 : HEADERS =====
print("\n=== TEST 6 : Headers ===")

try:
    headers = {
        "Authorization": "Bearer 123456"
    }

    response_headers = requests.get(
        "https://httpbin.org/headers",
        headers=headers,
        verify=False
    )

    print(response_headers.json())

except Exception as e:
    print("Erreur headers:", e)


# ===== TEST 7 : WEB SCRAPING =====
print("\n=== TEST 7 : Web Scraping ===")

try:
    response = requests.get(
        "https://www.example.com",
        verify=False
    )

    soup = BeautifulSoup(response.content, "html.parser")

    title = soup.title.text
    paragraph = soup.find("p").text
    links = [a["href"] for a in soup.find_all("a")]

    print("Titre:", title)
    print("Paragraphe:", paragraph)
    print("Liens:", links)

except Exception as e:
    print("Erreur scraping:", e)