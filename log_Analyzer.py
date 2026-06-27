import re

filepath = 'logs/logs.txt'

def openfile(file):
    filetoOpen = open(file, 'r')
    return filetoOpen

def research(logspattern, patternName):
    events = {}
    for search in openfile(filepath):
        for pattern, patternN in zip(logspattern, patternName):
            reg = re.search(pattern, search)
            if reg:
                match = reg.group(1)
                events.setdefault(patternN, {})
                events[patternN].setdefault(match, 0)
                events[patternN][match] += 1
    return events
 
def correlation(statPattern):
    statistique = {}
    for search1 in openfile(filepath):
        statreg = re.search(statPattern, search1)
        if statreg:
            kindmatch = statreg.group(1)
            assetmatch = statreg.group(2)
            statistique.setdefault(kindmatch, {})
            statistique[kindmatch].setdefault(assetmatch, 0)
            statistique[kindmatch][assetmatch] += 1
    return statistique

def rapport():
    kd = r'^\S+\s+\S+\s+(\w+)'
    ass = r'^\S+\s+\S+\s+\S+\s+(\w+)'
    msg = r'MSG="(.*?)"'
    evt = r'EVENT=(\w+)'
    tg = r'TAG=(\w+)'
    stats = r'^\S+\s+\S+\s+(\w+)\s+(\w+)'
    patt = [kd, ass, evt, tg, msg]
    patterns = ['Kinds', 'Assets', 'Events', 'Tags', 'Messages']
    totalLog = 0
    maxalertKey = 0
    maxalertValue = 0

    view = research(patt, patterns)
    moreDetail = correlation(stats)

    rapport = open('Rapport log.txt', 'w')
    rapport.write("Rapport d'analyse du log\n".rjust(33))

    for principalKey, principalValue in view.items():
        print(principalKey, ':', 'Number of alerts')
        rapport.write('\n' + principalKey + ' : ' + 'Number of alerts' + '\n')
        for secondaryKey, secondaryValue in principalValue.items():
            print(secondaryKey, ':', secondaryValue)
            if secondaryValue >= maxalertValue:
                maxalertValue = secondaryValue
                maxalertKey = secondaryKey
            rapport.write(secondaryKey.ljust(40, '.') + ' : ' + str(secondaryValue) + '\n')
        print('\nTop Occurrence')
        rapport.write('\nTop Occurrence in ' + principalKey + '\n')
        print(maxalertKey, ':', maxalertValue)
        rapport.write(maxalertKey + ' : ' + str(maxalertValue) + '\n')
        maxalertKey = 0
        maxalertValue = 0
        print('')
        
    print('\nMore Detail')
    rapport.write('\nMore Detail\n')
    for morePrincipalKey, morePrincipalValue in moreDetail.items():
        print('')
        print(morePrincipalKey, ':', 'Number of assets')
        rapport.write('\n' + morePrincipalKey + ' : ' + 'Number of assets'+'\n')
        for moreSecondaryKey, moreSecondaryValue in morePrincipalValue.items():
            print(moreSecondaryKey, ':', moreSecondaryValue)
            if moreSecondaryValue >= maxalertValue:
                maxalertValue = moreSecondaryValue
                maxalertKey = moreSecondaryKey
            rapport.write(moreSecondaryKey.ljust(40, '.') + ' : ' + str(moreSecondaryValue)+'\n')
            totalLog = totalLog + moreSecondaryValue
        print('\nTop Occurrence')
        rapport.write('\nTop Occurrence in ' + morePrincipalKey + '\n')
        print(maxalertKey, ':', maxalertValue)
        rapport.write(maxalertKey + ' : ' + str(maxalertValue) + '\n')
        maxalertKey = 0
        maxalertValue = 0

    print('')
    print('Total number of log :', totalLog)
    rapport.write('\n'+'Total number of log : '+str(totalLog))
    return None
    
rapport()
