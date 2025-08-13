from curl_cffi import requests
def guessrank():
    try:
        headers = {
            'accept': 'application/json, text/javascript, */*; q=0.01',
            'accept-language': 'en-US,en;q=0.9',
            'priority': 'u=1, i',
            'referer': 'https://guessrank.games/valorant',
            'sec-ch-ua': '"Microsoft Edge";v="137", "Chromium";v="137", "Not/A)Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0',
            'x-requested-with': 'XMLHttpRequest',
            # 'cookie': 'soundEnabled=true; _ga=GA1.1.1029476520.1749824996; PHPSESSID=7684125438e74f88dff58801d207edab; __gads=ID=4d87294b0e78dc5a:T=1749824996:RT=1749824996:S=ALNI_MZN3WwCF1ahXZxl9cGFHZ3oQuBrFg; __eoi=ID=78d48bdfe206df55:T=1749824996:RT=1749824996:S=AA-AfjaCVngSFc235NEMoNtGUyFy; _ga_5B0GG2PV25=GS2.1.s1749824996$o1$g0$t1749824997$j59$l0$h0',
        }

        params = {
            'game': 'valorant',
        }
        res = requests.get("https://guessrank.games/includes/get_random_videos.php?game=valorant",params=params,headers=headers)
        if(res.status_code==200):
            return res.json()
        else:
            return 0
    except Exception as e:
        print("Lỗi với lỗi là : ",e)

    