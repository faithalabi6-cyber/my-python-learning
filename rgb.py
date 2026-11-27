full_dot = '●'
empty_dot = '○'
def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
         return "The character name should be a string"
    if name == "":
        return "The character should have a name"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"

    stats = [strength, intelligence, charisma]

    # cond 10
    for stat in stats:
        if not isinstance(stat, int):
            return "All stats should be integers"
        
    # cond 11
    for stat in stats:
        try:
            int(stat)

            for stat in stats:
                if stat < 1:
                    return "All stats should be no less than 1"
        except:
            return "All stats should be integers"
    #cond 14
    for stat in stats:
        if stat > 4:
            return "All stats should be no more than 4"
   
    #cond 16
    count = 0
    for stat in stats:
        count += stat
    
    #cond 17
    if not count == 7:
        return "The character should start with 7 points"

    #cond 18
    ans = ""

    # FOR NAME
    ans += name + "\n" + "STR "

    #FOR STRENGTH
    stren = ""
    for num in range(0, 10):
        if num < strength:
            stren += full_dot
        else:
            stren += empty_dot

    stren += "\n" + "INT "

    #FOR INTEL
    intel = ""
    for num in range(0, 10):
        if num < intelligence:
            intel += full_dot
        else:
            intel += empty_dot

    intel += "\n" + "CHA "

    #FOR CHAR
    cha = ""
    for num in range(0, 10):
        if num < charisma:
            cha += full_dot
        else:
            cha += empty_dot
    
    ans += stren + intel + cha
    return ans
print(create_character("Larah", 4, 2,1))

   

    
    
        
    
