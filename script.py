from bs4 import BeautifulSoup

def extract_text_from_html(html_content):
    """
    Extracts text from HTML content using BeautifulSoup.

    Args:
        html_content (str): The HTML content as a string.

    Returns:
        str: The extracted text.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    return soup.get_text(strip=True)

# Exemplo de uso:
if __name__ == "__main__":
    html = "<html><body><h1>Olá, mundo!</h1></body></html>"
    print(extract_text_from_html(html))