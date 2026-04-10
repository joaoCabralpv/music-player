import pygame
import asyncio

pygame.mixer.init()
playing_sound=False

async def play_music(file_path):
    playing_sound=False
    sound=pygame.mixer.Sound(file_path)
    lenght=sound.get_length()
    sound.play()
    await asyncio.sleep(lenght)
    playing_sound=True


class Music:
    name:str
    file:str

    def __init__(self,name,file):
        self.name=name
        self.file=file

    def play(self):
        play_music(self.file)
    
    def __str__(self):
        return self.name
        

class List:
    name:str
    songs:list[Music]

    def __init__(self,name,songs):
        self.name=name
        self.songs=songs

    def __str__(self):
        string="["
        not_first=False
        for song in self.songs:
            if not_first:
                string+=","
            else:
                not_first=True
            string+=str(song)
        string+="]"
        return string
        


def parse_file(file:str):
    split_file=file.split("::")[1::]
    lists=[]
    names=[]
    #print(split_file)
    for sub_list in split_file:
        music_list:list[Music]=[]
        #find name
        list_name=""
        #print(sub_list)
        i2=0
        for i in range(len(sub_list)):
            i2=i
            if sub_list[i:i+2] == "|(":
                #print(i)
                break
            #print(sub_list[i:i+2])
            list_name+=sub_list[i]
        list_name=list_name.strip()
        #find songs files
        #print("new sub list")
        #print(sub_list[i2])
        musics=(sub_list[i2+2:sub_list.find(")|")-2]).split("\n")
        #print("name:"+list_name)

        #print(i2)
        #print(sub_list.find(")|"))
        #print(sub_list)
        #print(musics)
        for music in musics:
            if music=="":
                continue
            splited=music.split("$")
            music_name=splited[1]
            path=splited[2]
            music_list.append(Music(music_name,path))
        lists.append(List(list_name,music_list))
        names.append(list_name)
    dictionary={}
    for i in range(len(names)):
        dictionary.update({names[i]:lists[i]})
    return dictionary


listionary=parse_file(open("playset.mp","r").read())
for item in listionary:
    print(item+":"+str(listionary[item]))