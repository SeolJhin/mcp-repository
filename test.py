import requests

# Riot Developer Portal에서 받은 API KEY입니다.
# 해당 값을 포함한 모든 종류의 KEY는 코드에 직접적으로 노출되지 않도록 하는 것이 좋습니다.
api_key = 'RGAPI-8c4047ae-6b0c-454c-992b-7c06911e4872'
user_name = '찌눙빼꼼'
user_tag = 'KR1'

# 아이템 이름 한글화
requesturl_items = "https://ddragon.leagueoflegends.com/cdn/16.1.1/data/ko_KR/item.json"
r_items = requests.get(requesturl_items)

# 방금 진행한 내전의 gameId값입니다. 클라이언트 대전기록에서 확인할 수 있습니다.
gameid = '찌눙빼꼼'
requesturl = "https://asia.api.riotgames.com/lol/match/v5/matches/"+str(gameid)+"/timeline?api_key="+api_key
r = requests.get(requesturl)

# 확인하려고 하는 PUUID
puuid = "5jCo_DB3ShlR7Qefm4sdk47l-tFSE3leyUDnlMN6MHDfAQAZ58qSvIvh5950cGhtm9C6a_fZ6373Qg"
participant_id = 0

print (r.json()['info']['participants'][0]['puuid'])

for i in range(10):
    if r.json()['info']['participants'][i]['puuid'] == puuid:
        participant_id = r.json()['info']['participants'][i]['participantId']

print ("===== "+ puuid +"님의 경기 기록 =====")
for i in range(len(r.json()['info']['frames'])):
    for j in range(len(r.json()['info']['frames'][i]['events'])):
        if r.json()['info']['frames'][i]['events'][j].keys().__contains__('participantId'):   
            if r.json()['info']['frames'][i]['events'][j]['participantId'] == participant_id:
                if r.json()['info']['frames'][i]['events'][j]['type'] == "ITEM_PURCHASED":
                    print ("아이템 구매: " + r_items.json()['data'][str(r.json()['info']['frames'][i]['events'][j]['itemId'])]['name'])
                if r.json()['info']['frames'][i]['events'][j]['type'] == "ITEM_SOLD":
                    print (r.json()['info']['frames'][i]['events'][j]['type'] + ": " + r_items.json()['data'][str(r.json()['info']['frames'][i]['events'][j]['itemId'])]['name'])
                if r.json()['info']['frames'][i]['events'][j]['type'] == "ITEM_UNDO":
                    print (r.json()['info']['frames'][i]['events'][j]['type'] + ": " + r_items.json()['data'][str(r.json()['info']['frames'][i]['events'][j]['itemId'])]['name'])
                if r.json()['info']['frames'][i]['events'][j]['type'] == "SKILL_LEVEL_UP":
                    print (r.json()['info']['frames'][i]['events'][j]['type'] + ": " + str(r.json()['info']['frames'][i]['events'][j]['skillSlot']))
                if r.json()['info']['frames'][i]['events'][j]['type'] == "BUILDING_KILL":
                    print (r.json()['info']['frames'][i]['events'][j]['type'] + ": " + r.json()['info']['frames'][i]['events'][j]['teamId']
                           + " -> " + r.json()['info']['frames'][i]['events'][j]['buildingType'])
                if r.json()['info']['frames'][i]['events'][j]['type'] == "ELITE_MONSTER_KILL":
                    print (r.json()['info']['frames'][i]['events'][j]['type'] + ": " + r.json()['info']['frames'][i]['events'][j]['killerId']
                           + " -> " + r.json()['info']['frames'][i]['events'][j]['monsterType'])
        
        # 어시스트 기록
        if r.json()['info']['frames'][i]['events'][j].keys().__contains__('assistingParticipantIds'):
            for k in range(len(r.json()['info']['frames'][i]['events'][j]['assistingParticipantIds'])):
                if r.json()['info']['frames'][i]['events'][j]['assistingParticipantIds'][k] == participant_id:
                    if r.json()['info']['frames'][i]['events'][j]['type'] == "CHAMPION_KILL":
                        print ("챔피언 처치 " + str(r.json()['info']['frames'][i]['events'][j]['killerId'])
                               + " -> " + str(r.json()['info']['frames'][i]['events'][j]['victimId']) + " (어시스트)")
                    if r.json()['info']['frames'][i]['events'][j]['type'] == "CHAMPION_SPECIAL_KILL":
                        print ("챔피언 처치 " + str(r.json()['info']['frames'][i]['events'][j]['killerId'])
                               + " -> " + r.json()['info']['frames'][i]['events'][j]['victimId'] + " (" + r.json()['info']['frames'][i]['events'][j]['specialKillType'] + " (어시스트)")
        
        # 챔피언 처치
        if r.json()['info']['frames'][i]['events'][j].keys().__contains__('victimId'):
            if r.json()['info']['frames'][i]['events'][j]['victimId'] == participant_id:
                if r.json()['info']['frames'][i]['events'][j]['type'] == "CHAMPION_KILL":
                    print ("챔피언 처치 " + str(r.json()['info']['frames'][i]['events'][j]['killerId'])
                           + " -> " + str(r.json()['info']['frames'][i]['events'][j]['victimId']) + " (데스)")
                if r.json()['info']['frames'][i]['events'][j]['type'] == "CHAMPION_SPECIAL_KILL":
                    print ("챔피언 처치 " + str(r.json()['info']['frames'][i]['events'][j]['killerId'])
                           + " -> " + str(r.json()['info']['frames'][i]['events'][j]['victimId']) + " (" + r.json()['info']['frames'][i]['events'][j]['specialKillType'] + ")")
        
        # 와드 킬 + 챔피언 킬
        if r.json()['info']['frames'][i]['events'][j].keys().__contains__('killerId'):
            if r.json()['info']['frames'][i]['events'][j]['killerId'] == participant_id and r.json()['info']['frames'][i]['events'][j].keys().__contains__('victimId'):
                print ("챔피언 처치 " + str(r.json()['info']['frames'][i]['events'][j]['killerId']) + " -> " + str(r.json()['info']['frames'][i]['events'][j]['victimId']) + " (킬)")
            if r.json()['info']['frames'][i]['events'][j].keys().__contains__('wardType') and r.json()['info']['frames'][i]['events'][j]['killerId'] == participant_id:
                print ("와드 제거 " + str(r.json()['info']['frames'][i]['events'][j]['killerId']) + " -> " + str(r.json()['info']['frames'][i]['events'][j]['wardType']))
        
        # 와드 사용 여부 확인
        if r.json()['info']['frames'][i]['events'][j].keys().__contains__('creatorId'):
            if r.json()['info']['frames'][i]['events'][j]['creatorId'] == participant_id:
                if r.json()['info']['frames'][i]['events'][j]['type'] == "WARD_PLACED":
                        print ("와드 사용: " + r.json()['info']['frames'][i]['events'][j]['wardType'])
