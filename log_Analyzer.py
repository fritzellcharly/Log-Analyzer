import re
import sys

def openfile(file):
    try:
        filetoOpen = open(file, 'r', encoding='utf-8')
        return filetoOpen
    except FileNotFoundError:
        print(f"(ERREUR) Fichier introuvable : {file}")
        sys.exit(1)

def analyze(filepath):
    events = {}
    stats = {}

    kd  = r'^\S+\s+\S+\s+(\w+)'
    ass = r'^\S+\s+\S+\s+\S+\s+(\w+)'
    msg = r'MSG="(.*?)"'
    evt = r'EVENT=(\w+)'
    tg  = r'TAG=(\w+)'
    statPattern = r'^\S+\s+\S+\s+(\w+)\s+(\w+)'

    patt     = [kd, ass, evt, tg, msg]
    patterns = ['Kinds', 'Assets', 'Events', 'Tags', 'Messages']

    filetoRead = openfile(filepath)
    for search in filetoRead:
        for pattern, patternN in zip(patt, patterns):
            reg = re.search(pattern, search)
            if reg:
                match = reg.group(1)
                events.setdefault(patternN, {})
                events[patternN].setdefault(match, 0)
                events[patternN][match] += 1

        statreg = re.search(statPattern, search)
        if statreg:
            kindmatch  = statreg.group(1)
            assetmatch = statreg.group(2)
            stats.setdefault(kindmatch, {})
            stats[kindmatch].setdefault(assetmatch, 0)
            stats[kindmatch][assetmatch] += 1

    filetoRead.close()
    return events, stats

def writeReport(view, moreDetail, outputFile):
    totalLog      = 0
    maxalertKey   = None
    maxalertValue = 0

    reportFile = open(outputFile, 'w', encoding='utf-8')
    reportFile.write("Log Analysis Report\n".rjust(31))

    for principalKey, principalValue in view.items():
        print(principalKey, ':', 'Number of alerts')
        reportFile.write('\n' + principalKey + ' : ' + 'Number of alerts' + '\n')
        for secondaryKey, secondaryValue in principalValue.items():
            print(secondaryKey, ':', secondaryValue)
            if secondaryValue > maxalertValue:
                maxalertValue = secondaryValue
                maxalertKey   = secondaryKey
            reportFile.write(secondaryKey.ljust(40, '.') + ' : ' + str(secondaryValue) + '\n')
        print('\nTop Occurrence')
        reportFile.write('\nTop Occurrence in ' + principalKey + '\n')
        print(maxalertKey, ':', maxalertValue)
        reportFile.write(str(maxalertKey) + ' : ' + str(maxalertValue) + '\n')
        maxalertKey   = None
        maxalertValue = 0
        print('')

    print('\nMore Detail')
    reportFile.write('\nMore Detail\n')
    for morePrincipalKey, morePrincipalValue in moreDetail.items():
        print('')
        print(morePrincipalKey, ':', 'Number of assets')
        reportFile.write('\n' + morePrincipalKey + ' : ' + 'Number of assets' + '\n')
        for moreSecondaryKey, moreSecondaryValue in morePrincipalValue.items():
            print(moreSecondaryKey, ':', moreSecondaryValue)
            if moreSecondaryValue > maxalertValue:
                maxalertValue = moreSecondaryValue
                maxalertKey   = moreSecondaryKey
            reportFile.write(moreSecondaryKey.ljust(40, '.') + ' : ' + str(moreSecondaryValue) + '\n')
            totalLog = totalLog + moreSecondaryValue
        print('\nTop Occurrence')
        reportFile.write('\nTop Occurrence in ' + morePrincipalKey + '\n')
        print(maxalertKey, ':', maxalertValue)
        reportFile.write(str(maxalertKey) + ' : ' + str(maxalertValue) + '\n')
        maxalertKey   = None
        maxalertValue = 0

    print('')
    print('Total number of log :', totalLog)
    reportFile.write('\n' + 'Total number of log : ' + str(totalLog))
    reportFile.close()
    return None

def report():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = 'logs/logs.txt'
        
    outputFile = 'log_Report.txt'

    view, moreDetail = analyze(filepath)
    writeReport(view, moreDetail, outputFile)
    return None

report()
