from flask import *
import pymysql
import pymysql.cursors
# step8- on add products
import os


# create a flask application
app = Flask(__name__)

# Configure the upload folder
app.config['UPLOAD_FOLDER'] = 'static/images'
# create the root of the Api(endpoint)
@app.route("/api/signup", methods = ['POST'])

# create a function to handle the signup process
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        passwd = request.form["passwd"]
        phone = request.form["phone"] 

        # connect to the database for data storage
        connection = pymysql.connect(host='localhost', user='root', password='', database='SokoGarden')

        # insert the data to the database
        # cursor-allows to run SQL queries in python(it is a module)
        cursor = connection.cursor()
        cursor.execute('insert into users(username, email, passwd,phone)values(%s, %s, %s,%s)',(username, email, passwd, phone))

        # cursor saves or commits data to the database
        connection.commit()

        return jsonify({
            "success": "Thank you for joining"
        })

# create a function to handle signin

#step 1-define the route
@app.route('/api/signin', methods = ['POST'])

# step 2-create a function
def signin():
    #step-3 extract POST data
    email = request.form['email']
    passwd = request.form['passwd']

    # step4-connect to the database
    connection = pymysql.connect(host = 'localhost', user = 'root', passwd='', database='SokoGarden')

    #  step-5 create a cursor to return results in a dictionary, initiallize connection
    cursor = connection.cursor(pymysql.cursors.DictCursor)

    # step-6 sql query to select from the users table; email and password
    sql = "select * from users where email = %s and passwd = %s"

    # step-7 prepare data to replace the placeholders
    data = (email, passwd)

    # step- 8 use the cursor to exceute the sql providing the data to replace the placeholders
    cursor.execute(sql, data)

    # step- 9 check how many rows are found in the data
    count = cursor.rowcount 

    # step-10 count if rows are zero-print invalid credentials/no user found
    if count  == 0:
        return jsonify({
            "message" :"Log in failed"
        })
    else:
        # else there is a user, return a message to say login successfully and all user details.
        #  fetchone()  to get all the user login details
        user = cursor.fetchone()

     # step-11 return the login message with user details as a dictionary
        return jsonify({
            "message":"Login Success",
            "user": user
        }) 

#Add products function

#Step 1-define the route
@app.route("/api/add_product",methods=['POST'])

#step 2-create a function to perform the art of adding products
def add_product():
    if request.method == "POST":

        #step 3- Extract the data from the form
        product_name = request.form['product_name']
        product_description = request.form['product_description']
        product_cost = request.form['product_cost']

        # product_photo = request.form['product_photo']
        #extract the image data
        photo = request.files['product_photo']

        # step9-get the image file 
        filename = photo.filename

        #step11-Specify where the image will be saved(in static folder)-image path
        photo_path = os.path.join(app.config['UPLOAD_FOLDER'], filename) 

        #save the image
        photo.save(photo_path)

        #step 4- connect to the database
        connection = pymysql.connect(host= 'localhost', user= 'root', password= '', database='SokoGarden')

        #step5- prepare and execute query to insert the data into our database
        cursor = connection.cursor()

        cursor.execute('INSERT INTO product_details(product_name, product_description, product_cost, product_photo)VALUES(%s,%s,%s,%s)', (product_name, product_description,product_cost, filename))

        # step6- commit/save the changes made in the database
        connection.commit()

        # step7-return the success message
        return jsonify({
            'Success':'Product added successfully'
        })


# get products function
# define the route
@app.route("/api/get_product_details", methods=['GET'])


# step2-create a function
def get_product_details():

    # connect to the databse with a dictcursor for direct dictionary results
    connection = pymysql.connect(host= 'localhost', user='root', password= '', database='SokoGarden')

    # create the cursor object and fetch all the data from the product details table
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    cursor.execute('SELECT * FROM product_details')
    product_details = cursor.fetchmany(3)

    # close the database connection
    connection.close()

    # return the fetched products
    return product_details

# mpesa stk push payment
import datetime
import base64
import requests
from requests.auth import HTTPBasicAuth

# define the route
# @app.route('/api/mpesa_payment',methods=['POST'])
# def mpesa_payment():
#     if request.method == "POST":
#         amount = request.form['amount']
#         phone = request.form['phone']


#         # credentials from the daraja API
#         consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
#         consumer_secret = "amFbAoUByPV2rM5A"

#         # Access token url
#         api_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"

#         # request access token
#         r = requests.get(api_url, auth=HTTPBasicAuth(consumer_key, consumer_secret))

#         data = r.json()
#         access_token = "Bearer" + " " + data['access_token']

#         # generate the time stamp for the transaction
#         timestamp = datetime.datetime.today().strftime("%Y%m%d%H%M%S")

#         # the passkey from Safaricom
#         passkey = "bfb279f9a9dbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"

#         # business short code like paybill
#         business_short_code = "174379"

#         # create the password 
#         data = business_short_code + passkey + timestamp

#         # encode the password
#         encoded = base64.b64encode(data.encode())

#         # convert the encoded passkey to a stream_template_string
#         password = encoded.decode('utf-8')
#         # this transforms the password to a readerble text

#         # create payment payload
#         payload = {
#             'Business_short_code' :'174379',
#             'password' : "{}".format(password),
#             'transactionType': 'CustomerPaybillOnline',
#             'Amount' : amount,
#             'ParyA' : phone,
#             'PartyB': '174379',
#             'PhoneNumber' : phone,
#             'AccountReference' : "account",
#             'transactionDesc' : "account"

#         }

#         # HTTP Headers
#         headers = {
#             "Authorization" : access_token,
#             "Content-type" : "application/json"

#         }

#         # stk push api endpoint
#         url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"

#         # send the request to safaricom
#         response = requests.post(url, json=payload, headers=headers)

#         # print the response
#         print(response.text)

#         # return respose to the client
#         return jsonify({
#             "message" : "please complete payment in your phone and we will deliver in minutes"
#         })





# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"

        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']

        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')

        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }

        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }

        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})
    




    








# run the app
if __name__ == '__main__':
    app.run(debug=True)