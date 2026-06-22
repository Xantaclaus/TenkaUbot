import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "50"))

DEVS = list(map(int, os.getenv("DEVS", "1109269391").split()))

API_ID = int(os.getenv("API_ID", "30402150"))

API_HASH = os.getenv("API_HASH", "dae3706888c8a565c0fb228ce9f27bbc")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8969449898:AAEoEbIO82ZS_OTMizf1Wu3GsQPpMDZ4OLU")

OWNER_ID = int(os.getenv("OWNER_ID", "1109269391"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-5279775396 -1002044997044 -1002022625433 -1002050846285 -1002400165299 -1002416419679 -1001473548283").split()))

RMBG_API = os.getenv("RMBG_API", "a6q")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://Tenkasion:<db_password>@cluster0.hlc7qgy.mongodb.net/?appName=Cluster0")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-5279775396"))
