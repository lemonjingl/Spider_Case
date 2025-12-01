import requests

url='https://fanyi.baidu.com/sug'

headers={
'accept':'*/*',
'accept-encoding':'gzip, deflate, br, zstd',
'accept-language':'zh-CN,zh;q=0.9',
'cache-control':'no-cache',
'connection':'keep-alive',
'content-length':'21',
'content-type':'application/x-www-form-urlencoded',
'cookie':'__bid_n=18ab3cde1b71008e9fecb2; REALTIME_TRANS_SWITCH=1; FANYI_WORD_SWITCH=1; HISTORY_SWITCH=1; SOUND_SPD_SWITCH=1; SOUND_PREFER_SWITCH=1; Hm_lvt_64ecd82404c51e03dc91cb9e8c025574=1710903362,1710946795; PSTM=1711964404; BIDUPSID=CE8C6E709313A41A0518DB276E42F71D; BDUSS=k4QjFDaHVzNmZoNzBkV1BmQmR-Y3o3Si1ublNRdkUxZk1ieGh3Ym0wM1RrTkptRVFBQUFBJCQAAAAAAAAAAAEAAAC47d~2bmluZ21lbmdqaWVrb3UAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAANMDq2bTA6tmTV; BDUSS_BFESS=k4QjFDaHVzNmZoNzBkV1BmQmR-Y3o3Si1ublNRdkUxZk1ieGh3Ym0wM1RrTkptRVFBQUFBJCQAAAAAAAAAAAEAAAC47d~2bmluZ21lbmdqaWVrb3UAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAANMDq2bTA6tmTV; BAIDUID=47C72FDE7DE19C4D44A9EA48085663D3:FG=1; BAIDUID_BFESS=47C72FDE7DE19C4D44A9EA48085663D3:FG=1; BA_HECTOR=0g052k2g21ala1050h848h0hatfcl51jrmhdg1u; ZFY=6ec5yRPSHxFdPHKfEXMEkqHB2J9QngYNnrOu7eCTdmQ:C; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; H_WISE_SIDS=62037_62114_62176_62184_62187_62180_62195_62228; arialoadData=false; BDRCVFR[feWj1Vr5u3D]=I67x6TjHwwYf0; PSINO=7; H_PS_PSSID=61027_61680_62114_62145_62167_62176_62184_62187_62180_62195_62235_62228_62259_62284; delPer=0; ab_sr=1.0.1_MTg2YjFiZTFkM2MwYTA4ZTMyZmYwNDYzMTM2MGU0YjM5YTk4MDMwOGY5NTllNDhhMzFjODgwMjY3OWE5ZDIwNWM2OTA5Y2I2M2EyOTY5YTEyN2VkZmQ2MjUzZGM5OTdhNTc5N2UxOWU0MGYxNDY0NWNhNTYyNTdkMDIwOWQyN2VjZTVkODdmYWFiMWRmNGRiYmQxOTY5MjFiZGRlNGE4OA==; RT="z=1&dm=baidu.com&si=1363a957-e52e-4d62-aada-106dae8cb6f0&ss=m7j492l9&sl=4&tt=6a4&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=2v0z"',
'host':'fanyi.baidu.com',
'origin':'https://fanyi.baidu.com',
'pragma':'no-cache',
'referer':'https://fanyi.baidu.com/mtpe-individual/multimodal',
'sec-ch-ua':'"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
'sec-ch-ua-mobile':'?0',
'sec-ch-ua-platform':'"Windows"',
'sec-fetch-dest':'empty',
'sec-fetch-mode':'cors',
'sec-fetch-site':'same-origin',
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
}

data={
"kw": "加油"
}

res=requests.post(url,headers=headers,data=data)
print(res.json()['data'][0]['v'].split(';')[0])