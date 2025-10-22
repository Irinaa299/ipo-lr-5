#Ирина
with open ("text.txt","r",encoding='utf-8') as file: # открываем наш файл для чтения
    text =file.read() # читаем файл
    words =text.split() # вводим счетчик слов
    count =len(words) # вводим счетчик слов
print("количество слов в файле :",{count}) # выводим кол-во слов в файле





