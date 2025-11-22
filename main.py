import requests 

API_URL="https://official-joke-api.appspot.com/random_ten"

response=requests.get(API_URL)

if response.status_code==200:
    data=response.json()
    for i in range(0,10):
        print("Joke {}".format(i+1))
        print(data[i]["setup"])
        print(data[i]["punchline"])
        print("")
else:
    print("error inconnecting")