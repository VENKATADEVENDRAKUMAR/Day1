str=' all silver tea cups'
for i in range(len(str)):
    if str[i]==' 'and str[i+1]!=' ':
        str = str[:i+1]+str[i+1].upper()+str[i+2:]
print(str)