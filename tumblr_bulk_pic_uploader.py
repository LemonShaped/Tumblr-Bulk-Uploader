import pytumblr
import os


#####

# Paste in your tokens and blog name

consumer_key = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
consumer_secret = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'

oauth_token = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
oauth_secret = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'

blog_name = 'your-blog'

#####


client = pytumblr.TumblrRestClient(consumer_key, consumer_secret, oauth_token, oauth_secret)

files = os.listdir("./images")

for f in files:
    file = str(f)


    response = client.create_photo(
        blog_name,
        data="images/"+file,
        state="queue", # published, draft, queue, private
        #caption="some caption",
        #tags=['example', 'tag2'],
    )
    #refer to: https://github.com/tumblr/pytumblr


    print("uploading", file, ":", response)

print("\n\nuploaded")
