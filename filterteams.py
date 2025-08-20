from db import *
import requests
import itertools
import operator
import random
from operator import itemgetter,attrgetter, methodcaller
def getLogicCombinations(players,scoreprediction,teams,fixedplayers):
	teamA=teams[0]["team1"]
	teamB=teams[0]["team2"]
	print(teamA)
	Agk=[]
	Adef=[]
	Amid=[]
	Ast=[]
	Bgk=[]
	Bdef=[]
	Bmid=[]
	Bst=[]
	print(len(players))
	for x in players:
		if x[1]==teamA:
			if x[2]=="GK":
				Agk.append(x)
			elif x[2]=="DEF":
				Adef.append(x)
			elif x[2]=="MID":
				Amid.append(x)
			elif x[2]=="ST":
				Ast.append(x)
		if x[1]==teamB:
			if x[2]=="GK":
				Bgk.append(x)
			elif x[2]=="DEF":
				Bdef.append(x)
			elif x[2]=="MID":
				Bmid.append(x)
			elif x[2]=="ST":
				Bst.append(x)
	teams=[]
	if scoreprediction!="None":
		temp_templates=getTemplates(scoreprediction)
	else:
		temp_templates=getTemplatesAll()
	print(len(temp_templates))
	templates={}
	templates[scoreprediction]=[]
	for i in temp_templates:
		x={}
		x["teamA"]=[i["agk"],i["adef"],i["amid"],i["ast"]]
		x["teamB"]=[i["bgk"],i["bdef"],i["bmid"],i["bst"]]
		x["cap"]=i["cap"]
		x["vc"]=i["vc"]
		templates[scoreprediction].append(x)
	# teams=[]
	if scoreprediction!=None:
		for i in templates[scoreprediction]:
			teams.extend(getTeams(Agk,Adef,Amid,Ast,Bgk,Bdef,Bmid,Bst,i["teamA"],i["teamB"],i["cap"],i["vc"],scoreprediction))
	# finalteams=[]
	# for team in teams:
	# 	tempteam=[]
	# 	for y in team:
	# 		tempteam.append(y[3])
	# 	if all(item in tempteam for item in fixedplayers):
	# 		finalteams.append(team)
	# finalteams=[]
	# for team in teams:
	# 	tempteam=[]
	# 	for y in team:
	# 		tempteam.append(y[3])
	# 		mpcount=0
	# 		for item in tempteam:
	# 			if item in fixedplayers:
	# 				mpcount=mpcount+1
	# 		if mpcount > 7:
	# 			finalteams.append(team)
		# if all(item in tempteam for item in fixedplayers):
		# 	finalteams.append(team)
	# print(len(finalteams))
	return teams

def getTeams(Agk,Adef,Amid,Ast,Bgk,Bdef,Bmid,Bst,teamA,teamB,cap,vc,scoreprediction):
	teams=[]
	if teamA[0]!=0:
		if len(Agk) < teamA[0]:
			return teams
	if teamA[1]!=0:
		if len(Adef) < teamA[1]:
			return teams
	if teamA[2]!=0:
		if len(Amid) < teamA[2]:
			return teams
	if teamA[3]!=0:
		if len(Ast) < teamA[3]:
			return teams
	if teamB[0]!=0:
		if len(Bgk) < teamB[0]:
			return teams
	if teamB[1]!=0:
		if len(Bdef) < teamB[1]:
			return teams
	if teamB[2]!=0:
		if len(Bmid) < teamB[2]:
			return teams
	if teamB[3]!=0:
		if len(Bst) < teamB[3]:
			return teams
	if scoreprediction!="None":
		rangenum=10000
	else:
		rangenum=3000
	for k in range(0,rangenum):
		team=[]
		team.extend(random.sample(Agk,teamA[0]))
		team.extend(random.sample(Adef,teamA[1]))
		team.extend(random.sample(Amid,teamA[2]))
		team.extend(random.sample(Ast,teamA[3]))
		team.extend(random.sample(Bgk,teamB[0]))
		team.extend(random.sample(Bdef,teamB[1]))
		team.extend(random.sample(Bmid,teamB[2]))
		team.extend(random.sample(Bst,teamB[3]))
		if team not in teams:
			team=set(team)
			team=list(team)
			print(team)
			if len(team)==11:
				team=sorted(team, key=operator.itemgetter(2))
				count=0
				for x in teams:
					z=intersection(x,team)
					if z > count:
						count=z
				print(count)
				if count <= 8:
					team.append(cap)
					team.append(vc)
					teams.append(team)
	print(len(teams))
	return teams

def intersection(lst1, lst2):
    lst3 = [value for value in lst1 if value in lst2]
    return len(lst3)

def filterCombinations(inputcombination,validcombinations):
	teams=[]
	x=inputcombination.split("-")
	INWKcount=int(x[0])
	INBATcount=int(x[1])
	INALcount=int(x[2])
	INBOWLCount=int(x[3])
	for team in validcombinations:
		WKcount=0
		BATcount=0
		BOWLCount=0
		ALcount=0
		for y in range(0,11):
			if team[y][2]=="WK":
				WKcount=WKcount+1
			elif team[y][2]=="BOWL":
				BOWLCount=BOWLCount+1
			elif team[y][2]=="ALL":
				ALcount=ALcount+1
			else:
				BATcount=BATcount+1
		if INWKcount==WKcount and INBATcount==BATcount and INALcount==ALcount and INBOWLCount == BOWLCount:
			teams.append(team)
	return teams