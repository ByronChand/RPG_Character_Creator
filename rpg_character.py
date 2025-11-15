full_dot = '●'
empty_dot = '○'
# creating function and declaring variables
def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str): # checks if name is a string if not returns an error
        return 'The character name should be a string'
    if len(name) > 10: # checks length of name and makes sure that it's less than 10. if it's greater than 10 then returns error
        return 'The character name is too long'
    if ' ' in name: # checks if there are any spaces in name if there are returns a message
        return 'The character name should not contain spaces'
    if not all(isinstance(x, int) for x in[strength, intelligence, charisma]): # checks if stats are integers by taking all, all must be integers, and using isinstance to see if it's an integer then use x in place of the stats and using a list to assign each stat to x 
        return 'All stats should be integers'
    if any(x < 1 for x in [strength, intelligence, charisma]): # does the same thing as the previous lines 11-12 by applying each stat to x, but this time we use any to make it so that it gives this error if any stat is less than 1
        return 'All stats should be no less than 1'
    if any(x > 4 for x in [strength, intelligence, charisma]): # same as line 13-14 but checks if any are more than 4
        return 'All stats should be no more than 4'
    if strength + intelligence + charisma != 7: # all stats should equal to 7 if it's not equal to 7 you get an error != means not equal
        return 'The character should start with 7 points'
    # adds the string for each stat, multiplies the dot by the number assigned to it by creator then adds that with to remaining empty dots by taking the max amount of dots which is 10 and subtracting that by the user given info
    str_line = "STR " + full_dot * strength + empty_dot * (10 - strength)
    int_line = "INT " + full_dot * intelligence + empty_dot * (10 - intelligence)
    cha_line = "CHA " + full_dot * charisma + empty_dot * (10 - charisma)
    return name + '\n' + str_line + '\n' + int_line + '\n' + cha_line # returns name, characters stats and use '\n' to have it below each other so it's not on one line

print(create_character('ren', 4, 2, 1))