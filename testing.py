from bs4 import BeautifulSoup

def test_scraper_from_html(file_path="sample_case.html"):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            html = f.read()

        soup = BeautifulSoup(html, "html.parser")

        # Sample scraping logic — adjust according to actual HTML
        data = {}

        try:
            data['Filing Number'] = soup.find("td", string="Filing Number").find_next("td").text.strip()
        except:
            data['Filing Number'] = "Not Found"

        try:
            data['Registration Number'] = soup.find("td", string="Registration Number").find_next("td").text.strip()
        except:
            data['Registration Number'] = "Not Found"

        try:
            data['CNR Number'] = soup.find("td", string="CNR Number").find_next("td").text.strip()
        except:
            data['CNR Number'] = "Not Found"

        try:
            data['Next Hearing Date'] = soup.find("td", string="Next Hearing Date").find_next("td").text.strip()
        except:
            data['Next Hearing Date'] = "Not Found"

        print("🧪 Scraping Test Results:")
        for key, value in data.items():
            print(f"{key}: {value}")

    except FileNotFoundError:
        print(f"❌ File '{file_path}' not found. Save a working case page as HTML first.")
    except Exception as e:
        print("❌ Error while parsing:", str(e))

if __name__ == "__main__":
    test_scraper_from_html()
