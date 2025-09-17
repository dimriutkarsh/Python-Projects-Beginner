from instabot import Bot

bot = Bot() #initializing bot

bot.login(username="username", password="password")
#upload a photo
bot.upload_photo("image.jpg", caption="This is a caption")

#follow a user
bot.follow("username")
#unfollow a user
bot.unfollow("username")    

bot.like_hastag("coding", amount=10)
bot.comment("coding", "Great job!")

#send a dm to someone
bot.send_message("hey! i am utkarsh dimri",["username"])


