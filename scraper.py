import requests
from bs4 import BeautifulSoup

def fetch_case_details(case_type, case_number, filing_year):
    url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/index&state_cd=HR&dist_cd=10"
    
    # Make POST request (this part may vary depending on court's form structure)
    payload = {
        'state_cd': 'HR',
        'dist_cd': '10',
        'case_type': case_type,
        'case_number': case_number,
        'case_year': filing_year
    }
    session = requests.Session()
    res = session.post(url, data=payload)

    if res.status_code != 200:
        raise Exception("Unable to connect to the court portal.")

    soup = BeautifulSoup(res.text, 'html.parser')

    # This needs to be customized based on the actual court HTML structure.
    try:
        parties = soup.find('span', id='petres').text.strip()
        filing_date = soup.find('span', id='fdate').text.strip()
        hearing_date = soup.find('span', id='nxd').text.strip()
        order_link = soup.find('a', text='Click Here To View')["href"]

        data = {
            "parties": parties,
            "filing_date": filing_date,
            "hearing_date": hearing_date,
            "order_link": order_link
        }

        return data, res.text
    except Exception as e:
        raise Exception("Failed to parse case details. Check if the case number is valid.")
