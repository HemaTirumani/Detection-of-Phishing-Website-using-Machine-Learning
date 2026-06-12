import whois
from urllib.parse import urlparse
from URLFeatureExtraction import domainAge, domainEnd

domain_name = whois.whois("google.com")
print(f"Creation Date: {domain_name.creation_date}")
print(f"Expiration Date: {domain_name.expiration_date}")

# Let's call domainAge directly
age = domainAge(domain_name)
end = domainEnd(domain_name)
print(f"domainAge = {age}")
print(f"domainEnd = {end}")
