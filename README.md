# Reid's Reads

For an assignment, I had to create a console application that interacted with an API of my choice. I chose to use the _Google Books API_ to create a book recommendation service, because honestly who could avoid the Reid pun. Please follow the instructions below to run my **Reid's Reads** program and get some recommendations of your own.

### 1: Installation instructions

**Simple option:**

Run `pip install -r requirements.txt` to install the packages you'll need.

**Detailed option:**

I used `pip freeze > requirements.txt` to generate my `requirements.txt` file. Because of this it itemises the `requests` dependencies in case you want to more precisely replicate my environment. However, if you already have `requests` installed you should be fine on that front.

You may need to install `dotenv` though, if you don't have this already. You can use the command `pip install python-dotenv` for this. More details about this package can be found [here](https://pypi.org/project/python-dotenv/).

### 2: Google Books API instructions

The _Google Books API_ is free for all to use. For this project I've used an API key instead of OAuth 2.0 as I'm only using public data, so let's get that key for you. You'll just need to have a _Google_ account to get an API key. If you don't already have one, please create a _Google_ account then follow the instructions below.

To acquire an API key:

1. Open the [Credentials page](https://console.cloud.google.com/) in the API Console.

2. Create an API key in the Console by clicking `Create credentials > API key`. You can restrict the key before using it in production by clicking Restrict key and selecting one of the Restrictions.

![API Credentials](assets/assignment2grabs/1-apicredentials.png)

3. Start typing "book" in the Select API restrictions box and select `Books API`. Click `Create` at the bottom and you'll get your API key.

![Create API](assets/assignment2grabs/2-apicreate.png)

4. If you somehow lose your API key, just head back to the [Credentials page](https://console.cloud.google.com/) and you'll see your chosen API listed. Click the `Show key` button to reveal it again.

### 3: .env instructions

You'll need to create an `.env` file at the route of the `assignment-2` subdirectory to store your API key. Inside your `.env` file save the key you've just activated in the format:

`api_key=YOUR-KEY-GOES-HERE`