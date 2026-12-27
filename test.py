def accept_issues():
    """Issues description"""
    description = []
    for i in range(5):
        issue = input(f'Enter the issue{i+1}:')
        description.append(issue)
    return description
#print(accept_issues())
descriptions=accept_issues()
print(descriptions)

def count_words(descriptions):
    """Count words"""
    Stop_words = {'is','a','an','the','and','to'}
    Frequency ={}
    for description in descriptions:
         #ignore the cases(upper/lower)
        description = description.lower()
    #replace the punctuations with spaces
        for symbol in ".,!?;-":
            description = description.replace(symbol,"")
        words = description.split()
        for word in words:
            if word not in Stop_words:
                Frequency[word]=Frequency.get(word,0)+1
    return Frequency
Frequency=count_words(descriptions)

def display_results(Frequency):
    """Display the top 3 frequently occuring words"""
    sorted_words = sorted(Frequency.items(),key=lambda x:(-x[1],x[0]))
    print("\n top 3 frequently occuring words")
    for word,count in sorted_words[:3]:
            print(word,".",count)
    print("\n Total Unique meaningfulwords:",len(Frequency))
print(display_results(Frequency))

