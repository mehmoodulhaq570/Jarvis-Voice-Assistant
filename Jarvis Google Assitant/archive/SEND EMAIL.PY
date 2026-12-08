import yagmail

user = 'REMOVED@example.com'
app_password = 'your_app_password' # a token for gmail
to = 'REMOVED@example.com'

subject = 'test subject 1'
content = ['mail body content','pytest.ini','test.png']

with yagmail.SMTP(user, app_password) as yag:
    yag.send(to, subject, content)
    print('Sent email successfully')