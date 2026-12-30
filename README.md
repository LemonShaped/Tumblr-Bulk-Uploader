# Tumblr bulk uploader
### Upload many individual image posts to queue, drafts, published or private.

---

For this to work you will need [python](https://www.python.org/downloads/) and to register a tumblr application.


1. Download tumblr_bulk_pic_uploader.py or clone the repository.

2. Go to https://www.tumblr.com/oauth/apps and register an application.
   Put whatever in the required website and url fields.

2. It should appear here: https://www.tumblr.com/oauth/apps
   Copy your consumer key and secret keys.

3. Go to https://api.tumblr.com/console/calls/user/info
   Paste in your consumer key and secret, press authenticate.
   Log into tumblr if not already and then press allow.

4. Copy the oauth token and secret (the 3rd and 4th strings - the first 2 are the consumer keys)

5. Edit tumblr_bulk_pic_uploader.py and paste in your numbers into the relevant places.
   Put in your blog name.

6. In the same location as the script, create a folder called "images".
   Put all the images you want to upload in there. They will be uploaded in alphabetical order.

7. Run tumblr_bulk_pic_uploader.py


You can change it from queue to post drafts, private or published posts instead, and add captions and tags
