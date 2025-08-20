import json
f = open('investro.json')
data = json.load(f)
data=data["n50"]
sectors={}
for i in data:
  for j in i.keys():
    if j!="Stock Name" and  j!="Group" and  j!="Column2":
      if j in sectors.keys():
        sectors[j].append(i["Stock Name"])
      else:
        sectors[j]=[]
        sectors[j].append(i["Stock Name"])
print(sectors)
# for i in sectors:
#   for j in i:
#     print(sectors[i][j]["Stock Name"])
f.close()
# def genrateTeams():
#   for k in range(0,20000):
#     team=[]
#     team.extend(random.sample(finserve,teamA[0]))
#     team.extend(random.sample(infra,teamA[1]))
#     team.extend(random.sample(others,teamA[2]))
#     if team not in teams:
#       team=set(team)
#       team=list(team)
#       if len(team)==11:
#           team=sorted(team, key=operator.itemgetter(2))
#           team.append(Text)
#           teams.append(team)
#   return teams
