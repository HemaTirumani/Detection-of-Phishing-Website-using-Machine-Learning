import whois
from urllib.parse import urlparse
url = "http://google.com"
dns = 0
try:
    domain_name = whois.whois(urlparse(url).netloc)
    print("Whois succeed!")
except Exception as e:
    print(f"Whois failed: {e}")
    dns = 1
print(f"dns = {dns}")
