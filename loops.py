contacts ={
        "yusuf":"090123344555",
        "justice":"090123322",
        "morgak":"090123333",
        "jj":"090123344",
        "jay":"09012334455",
        }
#updating multiple data in a dictionary
contacts.update({"jef":2020202202,"justice":122222222,"yusuf":3999999999})
del contacts["morgak"]
jj =contacts.pop("jj")
print(contacts, len(contacts))
for keys,values in contacts.items():
    print(keys,values,)
    
movie_list =["troy", "squid game","royal suprise","john carter"]
movie_list.append("wonder woman")
movie_list.insert(1, "danfo christmas")
print(movie_list, type(movie_list))
for i in movie_list:
    print(i)
print("===============")
items =["bread", "sugar","milk","garri"]
prices =[300, 400,1000,500]
for x in items:
    for i in prices:
        print(x,i)
word = "programming"
new= ""
for char in word:
    if word.count(char)==1:
        new += char
        print(new)




        

        


