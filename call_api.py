import requests
import json

url = "https://fieldav-public.cbcity.nsw.gov.au/api/fieldTable"

headers = {
    "Accept": "*/*",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8,fr;q=0.7",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://fieldav-public.cbcity.nsw.gov.au",
    "Referer": "https://fieldav-public.cbcity.nsw.gov.au/?",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Linux"',
}

cookies = {
    "AMCVS_C9C53F90634042680A495FAB%40AdobeOrg": "1",
    "_gcl_au": "1.1.2141375040.1782806311",
    "AMCV_C9C53F90634042680A495FAB%40AdobeOrg": "179643557%7CMCIDTS%7C20635%7CMCMID%7C69682653638548345134315343825450836708%7CMCAAMLH-1783411110%7C8%7CMCAAMB-1783411110%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1782813510s%7CNONE%7CMCSYNCSOP%7C411-20642%7CvVersion%7C5.5.0",
    "_ga": "GA1.1.290178908.1782806311",
    "FPID": "FPID2.3.1SIZy1mC%2Fn8MP%2Bw9K5YUFNZoFdYmRaL%2BqpIbZhMakk8%3D.1782806311",
    "FPAU": "1.1.2141375040.1782806311",
    "_fbp": "fb.2.1782806311723.1902164258",
    "_gtmeec": "e30%3D",
    "_ga_NJV7DY7LLC": "GS2.1.s1782947088$o2$g0$t1782947089$j59$l0$h1046224383",
    "kndctr_C9C53F90634042680A495FAB_AdobeOrg_identity": "CiY2OTY4MjY1MzYzODU0ODM0NTEzNDMxNTM0MzgyNTQ1MDgzNjcwOFIRCKLmpbzxMxgBKgRBVVMzMAPwAZOYtv_xMw==",
    "ARRAffinity": "31506998aae23a5d0d828908c87319f274d3557015beab5c19a9556fd83b3613",
    "ARRAffinitySameSite": "31506998aae23a5d0d828908c87319f274d3557015beab5c19a9556fd83b3613",
    "JSESSIONID": "53B55F90FF351A54D2F3AAC0CFFD470F",
}

payload = {
    "filterCriteria": {
        "parkName": "beaman",
        "wardFilter": "",
        "suburbFilter": "",
        "parkNameFilter": "",
    }
}

response = requests.post(url, headers=headers, cookies=cookies, json=payload)
response.raise_for_status()
json_repsonse = response.json()
print(json.dumps(json_repsonse, indent=4, sort_keys=True))
