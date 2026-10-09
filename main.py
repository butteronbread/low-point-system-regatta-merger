import os
from copy import deepcopy
DIRECTORY = os.path.join(os.path.dirname(__file__))

def save_data(data, file):
    with open(os.path.join(DIRECTORY, f"{file}.txt"), "w") as f:
        f.write(data)

def load_data(file):
    file = os.path.join(DIRECTORY, f"{file}.txt")
    if os.path.exists(file):
        with open(file, "r") as f:
            return f.read()
    return None

equals = {
    0: {
        "Nationality": "0",
        "Sail number": "0",
        "Name": "0"
    },
    1: {
        "Nationality": "0",
        "Sail number": "0",
        "Name": "0"
    }
}

discards = 0

for i in range(2):
    for key in equals[i]:
        equals[i][key] = input(f"{key} for ranking {i+1}: ")
    discards += int(input(f"Discards for raking {i+1}: "))
    print()

# process data into dictionaries
texts = [load_data("1").splitlines(), load_data("2").splitlines()]
dicts = {}
headerPos = {}

for ranking in range(2):
    dicts[ranking] = {}
    headers = texts[ranking][0].split("\t")

    try:
        headerPos[ranking] = {"Nationality": headers.index(equals[ranking]["Nationality"]),
                            "Sail number": headers.index(equals[ranking]["Sail number"]),
                            "Name": headers.index(equals[ranking]["Name"])}
    except:
        print(f"Error: Header not found.")
        print("Terminating...")
        exit()

    for n, i in enumerate(headers):
        if i[0] == "R" and i != "Rank":
            headerPos[ranking][i] = n

    for n, line in enumerate(texts[ranking]):
        if n != 0:
            line = line.split("\t")
            key = f"{line[headerPos[ranking]['Nationality']]} {line[headerPos[ranking]['Sail number']]}"
    
            dicts[ranking][key] = {"Races": []}
            for i in headerPos[ranking]:
                if i[0] == "R":
                    dicts[ranking][key]["Races"].append(line[headerPos[ranking][i]])
                else:
                    dicts[ranking][key][i] = line[headerPos[ranking][i]]

totalRaces = [len(dicts[0][next(iter(dicts[0]))]["Races"]), len(dicts[1][next(iter(dicts[1]))]["Races"])]

# merge data
final = deepcopy(dicts[0])

for person in dicts[1]:
    if person in final:
        for i in dicts[1][person]["Races"]:
            final[person]["Races"].append(i)
    else:
        for i in range(totalRaces[0]):
            final[person] = dicts[1][person]
            final[person]["Races"].insert(0,len(dicts[0]) + 2)

for person in final:
    if person not in dicts[1]:
        for i in range(totalRaces[1]):
            final[person]["Races"].append(len(dicts[1]) + 2)

# process data into datatype and get score
for person in final:
    for i in range(len(final[person]["Races"])):
        if type(final[person]["Races"][i]) == str:
            final[person]["Races"][i] = int(final[person]["Races"][i].replace("(", "").replace(")", "").split()[0].split(".")[0])
    final[person]["Total"] = sum(final[person]["Races"])
    final[person]["Nett"] = sum(list(reversed(sorted(final[person]["Races"])))[discards:])

final = dict(sorted(final.items(), key=lambda x: x[1]['Nett']))

nameW = max(len(item['Name']) for item in final.values()) + 4
raceW = max(len("  ".join(str(race) for race in item['Races'])) for item in final.values()) + 4
print(f"     Sail number   {'Name':<{nameW}}{"  ".join([str(f"R{i}") for i in range(sum(totalRaces))]):<{raceW}}Total  Nett")

for n, i in enumerate(final):
    print(f"{f'{n+1}:':<4} {final[i]['Nationality']} {final[i]['Sail number']:<10}{final[i]['Name']:<{nameW}}{"  ".join(f'{str(race):<2}' for race in final[i]['Races']):<{raceW}}{final[i]['Total']:<7}{final[i]['Nett']}")

if input("\nSave to file? (y/n): ").lower() == "y":
    file = f"Rank\tNationality\tSail number\tName\t{"\t".join([str(f"R{i}") for i in range(sum(totalRaces))])}\tTotal\tNett\n"
    for n, i in enumerate(final):
        file += f"{n+1}\t{final[i]['Nationality']}\t{final[i]['Sail number']}\t{final[i]['Name']}\t{"\t".join(f'{str(race)}' for race in final[i]['Races'])}\t{final[i]['Total']}\t{final[i]['Nett']}\n"

    save_data(file, "merged")