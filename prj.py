from flask import Flask, render_template, request, redirect, url_for, session,make_response
from flask_cors import CORS
from flask_mysqldb import MySQL
from pytz import timezone
from datetime import datetime
from dateutil import parser 
import pytz
import json
from json import JSONEncoder
from werkzeug.utils import secure_filename
from flask_mail import Mail, Message



app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'qwer'
app.config['MYSQL_DB'] = 'lab_pedagogy'
CORS(app) 
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TLS'] = False 
app.config['MAIL_USE_SSL'] = True 
app.config['MAIL_USERNAME'] = 'shanaviv@jnnce.ac.in'
app.config['MAIL_PASSWORD'] = 'nhvw pasm yink jagq'
mail = Mail(app)
import random

app.secret_key = 'your secret key'
mysql = MySQL(app)
now_utc = datetime.now(timezone('UTC'))
now_asia = now_utc.astimezone(timezone('Asia/Kolkata'))

@app.route('/send-otp', methods=['POST'])
def send_otp():
    student_id = request.form.get('student_id')
    print(student_id)
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT email_id FROM student WHERE student_id=%s", (student_id,))
    email = cursor.fetchone()[0]
    if email:
        otp = random.randint(100000, 999999)
        otp=str(otp)
        print(otp)
        #session['otp'] = str(otp)  # Store OTP in session for verification
        cursor.execute('''DELETE from sotp where usn=%s''',(student_id,))
        mysql.connection.commit();
        cursor.execute('''INSERT INTO sotp values(%s,%s)''',(student_id,otp))
        mysql.connection.commit();
        
        # Send email
        msg = Message('Your OTP', sender='shanaviv@jnnce.ac.in', recipients=[email])
        msg.body = f"Your OTP is {otp}"
        mail.send(msg)
        
        return 'OTP sent'
    return 'Failed to send OTP'
@app.route('/reset-password', methods=['POST'])
def reset_password():
    student_id = request.form.get('studentid')
    otp = request.form.get('otp')
    new_password = request.form.get('new_password')
    cursor = mysql.connection.cursor()
    
   
    cursor.execute('''SELECT * from sotp where usn=%s and otp=%s''',(student_id,otp))
    crow=cursor.fetchone()
    if crow:
            
        cursor = mysql.connection.cursor()
        cursor.execute("UPDATE student SET password=MD5(%s) WHERE student_id=%s", (new_password, student_id))
        mysql.connection.commit()
        cursor.execute('''DELETE from sotp where usn=%s''',(student_id,))
        mysql.connection.commit()
        cursor.close()
        return 'Password reset successfully'
    else:
        return 'Invalid OTP'
    
@app.route('/isend-otp', methods=['POST'])
def isend_otp():
    instructor_id = request.form.get('instructor_id')
    print(instructor_id)
    cursor = mysql.connection.cursor()
    print(instructor_id)
    cursor.execute("SELECT email_id FROM instructor WHERE instructor_id=%s", (instructor_id,))
    email = cursor.fetchone()[0]
    if email:
        otp = random.randint(100000, 999999)
        otp=str(otp)
        print(otp)
        #session['otp'] = str(otp)  # Store OTP in session for verification
        cursor.execute('''DELETE from iotp where usn=%s''',(instructor_id,))
        mysql.connection.commit();
        cursor.execute('''INSERT INTO iotp values(%s,%s)''',(instructor_id,otp))
        mysql.connection.commit();
        
        # Send email
        msg = Message('Your OTP', sender='shanaviv@jnnce.ac.in', recipients=[email])
        msg.body = f"Your OTP is {otp}"
        mail.send(msg)
        
        return 'OTP sent'
    return 'Failed to send OTP'
@app.route('/ireset_password', methods=['POST'])
def ireset_password():
    instructor_id = request.form.get('instructorid')
    otp = request.form.get('otp')
    new_password = request.form.get('new_password')
    cursor = mysql.connection.cursor()
    
   
    cursor.execute('''SELECT * from iotp where usn=%s and otp=%s''',(instructor_id,otp))
    crow=cursor.fetchone()
    if crow:
            
        cursor = mysql.connection.cursor()
        cursor.execute("UPDATE instructor SET password=MD5(%s) WHERE instructor_id=%s", (new_password, instructor_id))
        mysql.connection.commit()
        cursor.execute('''DELETE from iotp where usn=%s''',(instructor_id,))
        mysql.connection.commit()
        cursor.close()
        return 'Password reset successfully'
    else:
        return 'Invalid OTP'
    
@app.route('/home',methods=['GET', 'POST'])
def home():
    return render_template('WEBSITE.html')
@app.route('/sreset',methods=['GET', 'POST'])
def sreset():
    return render_template('smail.html')
@app.route('/ireset',methods=['GET', 'POST'])
def ireset():
    return render_template('iemail.html')

@app.route('/about',methods=['GET', 'POST'])
def about():
    return render_template('about.html')
@app.route('/photo',methods=['GET', 'POST'])
def photo():
    return render_template('photo.html')
@app.route('/contact',methods=['GET', 'POST'])
def contact():
    return render_template('contact.html')

@app.route('/student',methods=['GET', 'POST'])
def student():
    return render_template('STUDENT.html')

@app.route('/instructor',methods=['GET', 'POST'])
def instructor():
    return render_template('INSTRUCTOR.html')


@app.route('/admin',methods=['GET', 'POST'])
def  admin():
    return render_template('ADMIN.html')


@app.route('/spage',methods=['GET', 'POST'])
def spage():
    return render_template('Spage.html')


@app.route('/apage',methods=['GET', 'POST'])
def apage():
    return render_template('Apage.html')


@app.route('/ipage',methods=['GET', 'POST'])
def ipage():
    return render_template('Ipage.html')

@app.route('/userreg',methods=['GET', 'POST'])
def userreg():
    return render_template('REGISTER.html')

@app.route('/addins',methods=['GET', 'POST'])
def addins():
    return render_template('addins.html')


@app.route('/course',methods=['GET', 'POST'])
def course():
    return render_template('addCourse.html')

@app.route('/experiment',methods=['GET', 'POST'])
def experimente():
    return render_template('addexperiments.html')

@app.route('/includes',methods=['GET', 'POST'])
def includes():
    return render_template('C_I_E.html') 

@app.route('/session',methods=['GET', 'POST'])
def session():
    return render_template('session.html')

@app.route('/supervisor',methods=['GET', 'POST'])
def supervisor():
    return render_template('supervisor.html')

@app.route('/teaches',methods=['GET', 'POST'])
def teaches():
    return render_template('teaches.html')

@app.route('/cenroll',methods=['GET', 'POST'])
def cenroll():
    return render_template('enroll.html')



import hashlib
@app.route('/register', methods=['GET','POST'])
def register():
    name=request.form.get('name')
    student_id=request.form.get('student_id')
    phone_number=request.form.get('phone_number')
    email_id=request.form.get('email_id')
    department=request.form.get('department')
    password=request.form.get('password')
    
    cursor=mysql.connection.cursor()
    #pwd = hashlib.md5(pwd.encode('utf-8')).digest()
    cursor.execute(''' INSERT INTO student(name,student_id,phone_number,email_id,department,password) VALUES(%s,%s,%s,%s,%s,MD5(%s))''',(name,student_id,phone_number,email_id,department,password))
    mysql.connection.commit()
    cursor.close()
    return "success"

@app.route('/enroll', methods=['GET','POST'])
def enroll():

    student_id=request.cookies.get('sid')
    course_code=request.form.get('course_code')
   
    cursor=mysql.connection.cursor()
    try:
        cursor.execute(''' INSERT INTO takes(student_id,course_code) VALUES(%s,%s)''',(student_id,course_code))
        mysql.connection.commit()
        cursor.close()
        return "success"
    except Exception as e:
        return str(e)


@app.route('/iregister', methods=['GET','POST'])
def iregister():
    name=request.form.get('name')
    instructor_id=request.form.get('instructor_id')
    phone_number=request.form.get('phone_number')
    email_id=request.form.get('email_id')
    department=request.form.get('department')
    password=request.form.get('password')
    specialization=request.form.get('specialization')
    cursor=mysql.connection.cursor()
    #pwd = hashlib.md5(pwd.encode('utf-8')).digest()
    cursor.execute(''' INSERT INTO instructor(name,instructor_id,phone_number,email_id,department,specialization,password) VALUES(%s,%s,%s,%s,%s,%s,MD5(%s))''',(name,instructor_id,phone_number,email_id,department,specialization,password))
    mysql.connection.commit()
    cursor.close()
    return "success"

@app.route('/userlogin', methods=['GET', 'POST'])

def userlogin():
    student_id=request.form.get('student_id')
    password=request.form.get('password')
    hashed_password= hashlib.md5(password.encode()).hexdigest()
    cursor=mysql.connection.cursor()
    cursor.execute(''' SELECT student_id FROM student WHERE student_id=%s and password=MD5(%s)''',(student_id,password))
    row=cursor.fetchone()
    sid=str(row[0])
    cursor.close()
    if row:
            response=make_response("success")
            response.set_cookie('sid',sid)    
            return response        
    else:
        return "Failed to login"
   


@app.route('/inslogin', methods=['GET', 'POST'])

def inslogin():
    instructor_id=request.form.get('instructor_id')
    password=request.form.get('password')
    hashed_password= hashlib.md5(password.encode()).hexdigest()
    cursor=mysql.connection.cursor()
    cursor.execute(''' SELECT * FROM instructor WHERE instructor_id=%s and password=MD5(%s)''',(instructor_id,password))
    row=cursor.fetchone()
    iid=str(row[0])
    cursor.close()
    if row:
            instructor_id = str(row[0])
            response=make_response("success")
            response.set_cookie('iid',iid)    
            return response
        
        
    else:
        return "Failed to login"

@app.route('/getsinfo', methods=['GET', 'POST'])

def getsinfo():
    sid=request.cookies.get('sid')
    cursor=mysql.connection.cursor()
    cursor.execute(''' SELECT student_idFROM student WHERE student_id=%s''',(sid,))
    row=cursor.fetchone()
    name=str(row[0])
    pno=str(row[2])
    email=row[3]
    dept=row[4]
    sstr="Name:"+name+"<br>Phone Number:"+pno+"<br>Email:"+email+"<br>Department:"+dept

    cursor.close()
    return sstr
@app.route('/getstudentinfo', methods=['GET', 'POST'])

def getstudentinfo():
    sid=request.cookies.get('sid')
    cursor=mysql.connection.cursor()
    cursor.execute(''' SELECT name,student_id,phone_number,email_id,department FROM student WHERE student_id=%s''',(sid,))
    row=cursor.fetchone()
    name=str(row[0])
    pno=str(row[2])
    email=row[3]
    dept=row[4]
    sstr="Name:"+name+"<br>Phone Number:"+pno+"<br>Email:"+email+"<br>Department:"+dept

    cursor.close()
    return sstr

@app.route('/getinstructorinfo', methods=['GET', 'POST'])

def getinstructorinfo():
    iid=request.cookies.get('iid')
    cursor=mysql.connection.cursor()
    cursor.execute(''' SELECT instructor_id,name,phone_number,email_id,department,specialization FROM instructor WHERE instructor_id=%s''',(iid,))
    row=cursor.fetchone()
    name=str(row[1])
    pno=str(row[2])
    email=row[3]
    dept=row[4]
    specialization=row[4]
    sstr="Name:"+name+"<br>Phone Number:"+pno+"<br>Email:"+email+"<br>Department:"+dept+"<br>specialization:"+specialization

    cursor.close()
    return sstr

@app.route('/adminlogin', methods =['GET', 'POST'])
def adminlogin():
    
    user_name = request.form.get('user_name')
    password = request.form.get('password')
    print(user_name, password)
    if user_name == 'admin' and password == 'aiml':
        #return redirect(url_for('adminlogin', username=username))
        return ('success')
    else:
        return ('Login failed')

    

@app.route('/addcourse', methods=['GET','POST'])
def addcourse():
    course_name=request.form.get('course_name')
    course_code=request.form.get('course_code')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO course(course_name,course_code) VALUES(%s,%s)''',(course_name,course_code))
    mysql.connection.commit()
    cursor.close()
    return "success"

@app.route('/addexperiment', methods=['GET','POST'])
def addexperiment():
    experiment_number=request.form.get('experiment_number')
    experiment_title=request.form.get('experiment_title')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO experiments(experiment_number,experiment_title) VALUES(%s,%s)''',(experiment_number,experiment_title))
    mysql.connection.commit()
    cursor.close()
    return "success"

@app.route('/cinclude', methods=['GET','POST'])
def cinclude():
    experiment_number=request.form.get('experiment_number')
    course_code=request.form.get('course_code')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO includes(experiment_number,course_code) VALUES(%s,%s)''',(experiment_number,course_code))
    mysql.connection.commit()
    cursor.close()
    return "success"



@app.route('/lsession', methods=['GET','POST'])
def lsession():
    lsid=request.form.get('lsid')
   
    day=request.form.get('day')
    time=request.form.get('time')
    location=request.form.get('location')
    course_code=request.form.get('course_code')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO lab_session(lsid,day,time,location,course_code) VALUES(%s,%s,%s,%s,%s)''',(lsid,day,time,location,course_code))
    mysql.connection.commit()
    cursor.close()
    return "success"
@app.route('/lsupervisor', methods=['GET','POST'])
def lsupervisor():
    instructor_id=request.form.get('instructor_id')
    lsid=request.form.get('lsid')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO supervises(instructor_id,lsid) VALUES(%s,%s)''',(instructor_id,lsid))
    mysql.connection.commit()
    cursor.close()
    return "success"

@app.route('/lteaches', methods=['GET','POST'])
def lteaches():
    instructor_id=request.form.get('instructor_id')
    course_code=request.form.get('course_code')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO teaches(instructor_id,course_code) VALUES(%s,%s)''',(instructor_id,course_code))
    mysql.connection.commit()
    cursor.close()
    return "success"




@app.route('/courseupdate', methods =['GET', 'POST'])
def courseupdate():
    course_name=request.form.get('course_name')
    course_code = request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE course SET course_name=%s,course_code=%s WHERE course_code=%s''',(course_name,course_code,course_code))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"
@app.route('/experimentupdate', methods =['GET', 'POST'])
def experimentupdate():
    experiment_number=request.form.get('experiment_number')
    experiment_title = request.form.get('experiment_title')
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE experiments SET experiment_number=%s,experiment_title=%s WHERE experiment_number=%s''',(experiment_number,experiment_title,experiment_number))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"
@app.route('/insupdate', methods =['GET', 'POST'])
def insupdate():
    name=request.form.get('name')
    instructor_id = request.form.get('instructor_id')
    phone_number=request.form.get('phone_number')
    email_id = request.form.get('email_id')
    department=request.form.get('department')
    specialization = request.form.get('specialization')
    
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE instructor SET name=%s,instructor_id=%s,phone_number=%s,email_id=%s,department=%s,specialization=%s WHERE instructor_id=%s''',(name,instructor_id,phone_number,email_id,department,specialization,instructor_id))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"

@app.route('/cupdate', methods =['GET', 'POST'])
def cupdate():
    course_name=request.form.get('course_name')
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE course SET course_name=%s,course_code=%s WHERE course_code=%s''',(course_name,course_code,course_code))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"


@app.route('/sessupdate', methods =['GET', 'POST'])
def sessupdate():
    lsid=request.form.get('lsid')
    day = request.form.get('day')
    
    time = request.form.get('time')
    location=request.form.get('location1')
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    print('inn')
    print(''' UPDATE lab_session SET day=%s ,time=%s,location=%s WHERE lsid=%s''',(day,time,location,lsid))
    cursor.execute(''' UPDATE lab_session SET course_code=%s,day=%s ,time=%s,location=%s WHERE lsid=%s''',(course_code,day,time,location,lsid))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"

@app.route('/inupdate', methods =['GET', 'POST'])
def inupdate():
    experiment_number=request.form.get('experiment_number')
    course_code = request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE includes SET experiment_number=%s,course_code=%s WHERE experiment_number=%s''',(experiment_number,course_code,experiment_number))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"

@app.route('/coursedelete', methods =['GET', 'POST'])
def coursedelete():
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM course WHERE course_code=%s''',(course_code))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"


@app.route('/experimentshow', methods =['GET', 'POST'])
def experimentshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM experiments")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(experiment_number)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(experiment_number)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=update("+str(experiment_number)+")></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del("+str(experiment_number)+")></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function update(experiment_number)
    {
       experiment_title=$("#B"+experiment_number).val();
       $.ajax({
        url: \"/experimentupdate\",
        type: \"POST\",
        data: {experiment_number:experiment_number,experiment_title:experiment_title},
        success: function(data){    
        alert(data);
        loadexperiment();
        }
       });
    }
   
    function del(experiment_number)
    {
    $.ajax({
        url: \"/experimentdelete\",
        type: \"POST\",
        data: {experiment_number:experiment_number},
        success: function(data){
            alert(data);
            loadexperiment();
        }
        });
    }
    function loadexperiment(){

       $.ajax({
        url: 'http://127.0.0.1:5000/experimentshow',
        type: 'POST',
        success: function(data){
          $('#eshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 


@app.route('/getmysessions', methods =['GET', 'POST'])
def getmysessions():
    
    cursor = mysql.connection.cursor()
    iid=request.cookies.get('iid')
    cursor.execute("SELECT L.day,L.time,L.location ,L.course_code FROM lab_session L,supervises S where L.lsid=S.lsid and S.instructor_id=%s",(iid,))
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 

@app.route('/getmyteach', methods =['GET', 'POST'])
def getmyteach():
    
    cursor = mysql.connection.cursor()
    iid=request.cookies.get('iid')
    cursor.execute("SELECT L.day,L.time,L.location ,L.course_code FROM lab_session L,teaches t where L.course_code=t.course_code and t.instructor_id=%s",(iid,))
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 

@app.route('/tdetails', methods =['GET', 'POST'])
def tdetails():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT instructor_id,name,phone_number,email_id,department,specialization FROM instructor ")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 
@app.route('/sdetails', methods =['GET', 'POST'])
def sdetails():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT name,student_id,phone_number,email_id,department FROM student ")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 
@app.route('/getmycourse', methods =['GET', 'POST'])
def getmycourse():
    
    cursor = mysql.connection.cursor()
    iid=request.cookies.get('iid')
    cursor.execute("SELECT C.course_name,C.course_code FROM course C,teaches t where C.course_code=t.course_code and t.instructor_id=%s",(iid,))
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 
@app.route('/getmylabsessions', methods =['GET', 'POST'])
def getmylabsessions():
    
    cursor = mysql.connection.cursor()
    sid=request.cookies.get('sid')
    print(sid)
    cursor.execute("SELECT L.day,L.time,L.location,L.course_code FROM lab_session L,takes t where L.course_code=t.course_code and t.student_id=%s",(sid,))
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"</tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt>=0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            cnt+=1
            
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    
    return rstr 


@app.route('/insshow', methods =['GET', 'POST'])
def insshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM instructor")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        if r=="password":
            continue
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    instructor_id=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                instructor_id=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==6:
                pass
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(instructor_id)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=update('"+str(instructor_id)+"')></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del('"+str(instructor_id)+"')></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function update(instructor_id)
    {
    //alert('aha no')
       name=$("#B"+instructor_id).val();
       phone_number=$("#C"+instructor_id).val();
       email_id=$("#D"+instructor_id).val();
       department=$("#E"+instructor_id).val();
       specialization=$("#F"+instructor_id).val();
       
       $.ajax({
        url: \"/insupdate\",
        type: \"POST\",
        data: {instructor_id:instructor_id,name:name,phone_number:phone_number,email_id:email_id,department:department,specialization:specialization},
        success: function(data){    
        alert(data);
        loadins();
        }
       });
    }
   
    function del(instructor_id)
    {
    $.ajax({
        url: \"/insdelete\",
        type: \"POST\",
        data: {instructor_id:instructor_id},
        success: function(data){
            alert(data);
            loadins();
        }
        });
    }
    function loadins(){

       $.ajax({
        url: 'http://127.0.0.1:5000/insshow',
        type: 'POST',
        success: function(data){
          $('#ishow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr


@app.route('/cshow', methods =['GET', 'POST'])
def cshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM course")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    course_code=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                course_code=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==6:
                pass
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(course_code)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=update('"+str(course_code)+"')></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del('"+str(course_code)+"')></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function update(course_code)
    {
    //alert('aha no')
       course_name=$("#B"+course_code).val();
       $.ajax({
        url: \"/cupdate\",
        type: \"POST\",
        data: {course_code:course_code,course_name:course_name},
        success: function(data){    
        alert(data);
        loadt();
        }
       });
    }
   
    function del(course_code)
    {
    $.ajax({
        url: \"/cdelete\",
        type: \"POST\",
        data: {course_code:course_code},
        success: function(data){
            alert(data);
            loadt();
        }
        });
    }
    function loadt(){

       $.ajax({
        url: 'http://127.0.0.1:5000/cshow',
        type: 'POST',
        success: function(data){
          $('#cshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr

@app.route('/insdelete', methods =['GET', 'POST'])
def instdelete():
    
    instructor_id=request.form.get('instructor_id')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM instructor WHERE instructor_id=%s''',(instructor_id,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"
@app.route('/experimentdelete', methods =['GET', 'POST'])
def experimentdelete():
    
    experiment_number=request.form.get('experiment_number')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM experiments WHERE experiment_number=%s''',(experiment_number,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"


@app.route('/cdelete', methods =['GET', 'POST'])
def cdelete():
    
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM course WHERE course_code=%s''',(course_code,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"
@app.route('/sshow', methods =['GET', 'POST'])
def sshow():
    print('aha no')
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM lab_session")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    print(rstr)
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    lsid=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            
            if cnt==0:
                lsid=row
                rstr=rstr+"<tr><td>"+str(row)+"</td>" 
           
            else:
                rstr=rstr+"<td>"+"<input type=text id=LS"+str(ll[cnt])+str(lsid)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=sesupdate("+str(lsid)+")></i></td>"
        rstr+="<td><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=sdel("+str(lsid)+")></i></td>"
       # print(rstr)
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    print(rstr)
    rstr=rstr+'''
    
    <script type=\"text/javascript\">
    function sesupdate(lsid)
    {
       
       time=$("#LSC"+lsid).val();
       day=$("#LSB"+lsid).val();
       
       location1=$("#LSD"+lsid).val();
       course_code=$("#LSE"+lsid).val();
       //alert(time+","+day+","+location1)
       $.ajax({
        url: \"/sessupdate\",
        type: \"POST\",
        data: {time:time,day:day,location1:location1,course_code:course_code,lsid:lsid},
        
        success: function(data){   
         
        alert(data);
        loadsession();
        }
       });
    }
   
    function sdel(lsid)
    {
    $.ajax({
        url: \"/sdelete\",
        type: \"POST\",
        data: {lsid:lsid},
        success: function(data){
            alert(data);
            loadsession();
        }
        });
    }
    function loadsession(){

       $.ajax({
        url: 'http://127.0.0.1:5000/sshow',
        type: 'POST',
        success: function(data){
          $('#sshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 

@app.route('/sdelete', methods =['GET', 'POST'])
def sdelete():
    
    lsid=request.form.get('lsid')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM lab_session WHERE lsid=%s''',(lsid,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"
@app.route('/sudelete', methods =['GET', 'POST'])
def sudelete():
    
    lsid=request.form.get('lsid')
    instructor_id=request.form.get('instructor_id')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM supervises WHERE lsid=%s and instructor_id=%s''',(lsid,instructor_id,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"

@app.route('/indelete', methods =['GET', 'POST'])
def indelete():
    
    course_code=request.form.get('course_code')
    experiment_number=request.form.get('experiment_number')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM includes WHERE experiment_number=%s and course_code=%s''',(experiment_number,course_code,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"
@app.route('/tdelete', methods =['GET', 'POST'])
def tdelete():
    
    instructor_id=request.form.get('instructor_id')
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM teaches WHERE instructor_id=%s and course_code=%s''',(instructor_id,course_code,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"

@app.route('/sushow', methods =['GET', 'POST'])
def sushow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM supervises")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Delete</th></tr>"
    cnt=0
    instructor_id=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                instructor_id=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(instructor_id)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id=SUP"+str(ll[cnt])+str(instructor_id)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del('"+str(instructor_id)+"')></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    
   
    function del(instructor_id)
    {
    var lsid=$("#SUPB"+instructor_id).val()
    $.ajax({
        url: \"/sudelete\",
        type: \"POST\",
        data: {instructor_id:instructor_id,lsid:lsid},
        success: function(data){
            alert(data);
            loadsu();
        }
        });
    }
    function loadsu(){

       $.ajax({
        url: 'http://127.0.0.1:5000/sushow',
        type: 'POST',
        success: function(data){
          $('#sushow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 

@app.route('/inshow', methods =['GET', 'POST'])
def inshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM includes")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Delete</th></tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(experiment_number)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id=SUP"+str(ll[cnt])+str(experiment_number)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del('"+str(experiment_number)+"')></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    
   
    function del(experiment_number)
    {
    var course_code=$("#SUPB"+experiment_number).val()
    $.ajax({
        url: \"/indelete\",
        type: \"POST\",
        data: {course_code:course_code,experiment_number:experiment_number},
        success: function(data){
            alert(data);
            loadin();
        }
        });
    }
    function loadin(){

       $.ajax({
        url: 'http://127.0.0.1:5000/inshow',
        type: 'POST',
        success: function(data){
          $('#inshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 

@app.route('/tshow', methods =['GET', 'POST'])
def tshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM teaches")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Delete</th></tr>"
    cnt=0
    instructor_id=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                instructor_id=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(instructor_id)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id=SUP"+str(ll[cnt])+str(instructor_id)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del('"+str(instructor_id)+"')></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    
   
    function del(instructor_id)
    {
    var course_code=$("#SUPB"+instructor_id).val()
    $.ajax({
        url: \"/tdelete\",
        type: \"POST\",
        data: {instructor_id:instructor_id,course_code:course_code},
        success: function(data){
            alert(data);
            loadt();
        }
        });
    }
    function loadt(){

       $.ajax({
        url: 'http://127.0.0.1:5000/tshow',
        type: 'POST',
        success: function(data){
          $('#tshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 
@app.route('/incshow', methods =['GET', 'POST'])
def incshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM includes")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    experiment_number=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                experiment_number=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(experiment_number)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(experiment_number)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=update("+str(experiment_number)+")></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del("+str(experiment_number)+")></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function update(course_code)
    {
       course_code=$("#B"+experiment_number).val();

       $.ajax({
        url: \"/inupdate\",
        type: \"POST\",
        data: {experiment_number:experiment_number,course_code:course_code},
        success: function(data){    
        alert(data);
        loadin();
        }
       });
    }
   
    function del(course_code)
    {
    $.ajax({
        url: \"/indelete\",
        type: \"POST\",
        data: {experiment_number:experiment_number},
        success: function(data){
            alert(data);
            loadin();
        }
        });
    }
    function loadin(){

       $.ajax({
        url: 'http://127.0.0.1:5000/inshow',
        type: 'POST',
        success: function(data){
          $('#inshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr 

@app.route('/deptinsert', methods =['GET', 'POST'])
def deptinsert():
    
    dname = request.form.get('dname')
    dloc = request.form.get('dloc')
    sdate = request.form.get('sdate')
    
    date_object = parser.parse(sdate)
    sdate = date_object.astimezone(pytz.timezone('Asia/Kolkata')) 
    #print(date_object)
    cursor = mysql.connection.cursor()
    cursor.execute(''' INSERT INTO dept(dname,dloc,sdate) VALUES(%s,%s,%s)''',(dname,dloc,sdate))
    mysql.connection.commit()
    cursor.close()
    return "Inserted successfully"

@app.route('/rtinsert', methods =['GET', 'POST'])

def rtinsert():
    rtname=request.form.get('rtname')
    rtdes=request.form.get('rtdes')
    cursor=mysql.connection.cursor()
    cursor.execute(''' INSERT INTO resourcetype(rtype,rtdesc) VALUES(%s,%s)''',(rtname,rtdes))
    mysql.connection.commit()
    cursor.close()
    return "Inserted successfully"

@app.route('/rinsert', methods =['GET', 'POST'])
def rinsert():
    
    
    rname = request.form.get('rname')
    rdes=request.form.get('rdes')
    rtid=request.form.get('rrtid')
    ravalue=request.form.get('ravalue')
    rstatus=request.form.get('rstatus')
    f = request.files['rfile']       
    filename = secure_filename(f.filename)
    now = datetime.now()
    dt_string = now.strftime("%d%m%Y%H%M%S")
    rimg=dt_string+"_"+filename
    f.save("static/resources/" + rimg)
    cursor = mysql.connection.cursor()
    cursor.execute(''' INSERT INTO resource(rname,rdesc,rtid,avalue,rimg,rstatus) VALUES(%s,%s,%s,%s,%s,%s)''',(rname,rdes,rtid,ravalue,rimg,rstatus))
    mysql.connection.commit()
    cursor.close()
    return "Inserted successfully"


@app.route('/deptupdate', methods =['GET', 'POST'])
def deptupdate():
    
    did=request.form.get('did')
    dname = request.form.get('dname')
    dloc = request.form.get('dloc')
    sdate = request.form.get('sdate')
    
    date_object = parser.parse(sdate)
    sdate = date_object.astimezone(pytz.timezone('Asia/Kolkata')) 
    #print(date_object)
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE dept SET dname=%s,dloc=%s,sdate=%s WHERE did=%s''',(dname,dloc,sdate,did))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"

@app.route('/rtupdate', methods =['GET', 'POST'])
def rtupdate():
    
    rtid=request.form.get('rtid')
    rtype = request.form.get('rtname')
    rtdesc = request.form.get('rtdes')
    
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE resourcetype SET rtype=%s,rtdesc=%s WHERE rtid=%s''',(rtype,rtdesc,rtid))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"


@app.route('/deptdelete', methods =['GET', 'POST'])
def deptdelete():
    
    did=request.form.get('did')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM dept WHERE did=%s''',(did,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"

@app.route('/rtdelete', methods =['GET', 'POST'])
def rtdelete():
    
    rtid=request.form.get('rtid')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM resourcetype WHERE rtid=%s''',(rtid,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"

@app.route('/rdelete', methods =['GET', 'POST'])
def rdelete():
    
    rid=request.form.get('rid')
    cursor = mysql.connection.cursor()
    cursor.execute(''' DELETE FROM resource WHERE rid=%s''',(rid,))
    mysql.connection.commit()
    cursor.close()
    return "Deleted successfully"

@app.route('/rtnameshow', methods =['GET', 'POST'])

def rtnameshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM resourcetype")
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+="<option value="+str(result[0])+">"+result[1]+"</option>"
    return rtnames    
        
           
@app.route('/deptshow', methods =['GET', 'POST'])
def deptshow():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM dept")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    did=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                did=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==3:
                rstr=rstr+"<td>"+"<input type=date id="+str(ll[cnt])+str(did)+" value="+str(row)+"></td>"  
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(did)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=update("+str(did)+")></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=del("+str(did)+")></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function update(did)
    {
       dname=$("#B"+did).val();
       dloc=$("#C"+did).val();
       sdate=$("#D"+did).val();
       $.ajax({
        url: \"/deptupdate\",
        type: \"POST\",
        data: {did:did,dname:dname,dloc:dloc,sdate:sdate},
        success: function(data){    
        alert(data);
        loaddepartments();
        }
       });
    }
   
    function del(did)
    {
    $.ajax({
        url: \"/deptdelete\",
        type: \"POST\",
        data: {did:did},
        success: function(data){
            alert(data);
            loaddepartments();
        }
        });
    }
    function loaddepartments(){

       $.ajax({
        url: 'http://127.0.0.1:5000/deptshow',
        type: 'POST',
        success: function(data){
          $('#dshow').html(data);
        }
      });
    }

    function loadaddcourse(){

       $.ajax({
        url: 'http://127.0.0.1:5000/addcourse',
        type: 'POST',
        success: function(data){
          $('#dshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr


@app.route('/rtshow', methods =['GET', 'POST'])
def rtshow():
    
    cursor = mysql.connection.cursor()

    cursor.execute("SELECT * FROM resourcetype")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    did=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                rtid=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
           
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(rtid)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=rupdate("+str(rtid)+")></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=rdel("+str(rtid)+")></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function rupdate(rtid)
    {
       //alert('aha no');
       rtname=$("#B"+rtid).val();
       rtdes=$("#C"+rtid).val();
       $.ajax({
        url: \"/rtupdate\",
        type: \"POST\",
        data: {rtid:rtid,rtname:rtname,rtdes:rtdes},
        success: function(data){
       
        alert(data);
        loadrtypes();
        }
       });
    }
   
    function rdel(rtid)
    {
    $.ajax({
        url: \"/rtdelete\",
        type: \"POST\",
        data: {rtid:rtid},
        success: function(data){
        alert(data);
        loadrtypes();
        }
        });
    }
   
    function loadrtypes(){
       $.ajax({
        url: 'http://127.0.0.1:5000/rtshow',
        type: 'POST',
        success: function(data){
          $('#rtshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr
@app.route('/rupdate', methods=['GET', 'POST'])

def rupdate():
    rtid=request.form.get('rtid')
    rname=request.form.get('rname')
    rdes=request.form.get('rdes')
    ravalue=request.form.get('ravalue')
    rstatus=request.form.get('rstatus')
    rid=request.form.get('rid')
    cursor = mysql.connection.cursor()
    cursor.execute(''' UPDATE resource SET rname=%s,rdesc=%s,rtid=%s,avalue=%s,rstatus=%s WHERE rid=%s''',(rname,rdes,rtid,ravalue,rstatus,rid))
    mysql.connection.commit()
    cursor.close()
    return "Updated successfully"
@app.route('/rshow', methods=['GET', 'POST'])

def rshow():
    cursor = mysql.connection.cursor()

    cursor.execute("SELECT * FROM resource")
    row_headers=[x[0] for x in cursor.description] 
    DBData = cursor.fetchall() 
    cursor.close()
    json_data=[]
    rstr="<table border><tr>"
    for r in row_headers:
        rstr=rstr+"<th>"+r+"</th>"
    rstr=rstr+"<th>Update</th><th>Delete</th></tr>"
    cnt=0
    did=-1
    for result in DBData:
        cnt=0
        ll=['A','B','C','D','E','F','G','H','I','J','K']
        for row in result:
            if cnt==0:
                rid=row
                rstr=rstr+"<td>"+str(row)+"</td>" 
            elif cnt==5:
                rfil="http://127.0.0.1:5000/static/resources/"+str(row)
                rstr=rstr+"<td>"+"<a href=\""+str(rfil)+"\" target=_blank>File</a></td>"
            else:
                rstr=rstr+"<td>"+"<input type=text id="+str(ll[cnt])+str(rid)+" value=\""+str(row)+"\"></td>"     
            cnt+=1
            
        rstr+="<td><a ><i class=\"fa fa-edit\" aria-hidden=\"true\" onclick=resupdate("+str(rid)+")></i></a></td>"
        rstr+="<td><a ><i class=\"fa fa-trash\" aria-hidden=\"true\" onclick=resdel("+str(rid)+")></i></a></td>"
        
        rstr=rstr+"</tr>"
    
    rstr=rstr+"</table>"
    rstr=rstr+'''
    <script type=\"text/javascript\">
    function resupdate(rid)
    {
       //alert('aha no');

       rname=$("#B"+rid).val();
       rdes=$("#C"+rid).val();
       rtid=$("#D"+rid).val();
       ravalue=$("#E"+rid).val();
       rstatus=$("#G"+rid).val();
       var fd=new FormData();
       fd.append('rname',rname);
       fd.append('rdes',rdes);
       fd.append('rtid',rtid);
       fd.append('ravalue',ravalue);
       fd.append('rstatus',rstatus);
       fd.append('rid',rid); 

       $.ajax({
        url: \"/rupdate\",
        type: \"POST\",
        data: fd,
        processData: false,
        contentType: false,
        success: function(data){
       
        alert(data);
        loadresources();
        }
       });
    }
   
    function resdel(rid)
    {
    $.ajax({
        url: \"/rdelete\",
        type: \"POST\",
        data: {rid:rid},
        success: function(data){
        alert(data);
        loadresources();
        }
        });
    }
   
    
    function loadresources(){
       $.ajax({
        url: 'http://127.0.0.1:5000/rshow',
        type: 'POST',
        success: function(data){
          $('#rshow').html(data);
        }
      });
    }
    
    
    </script>

'''
    return rstr

@app.route('/getsessionids', methods =['GET', 'POST'])

def getsessionids():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM lab_session")
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+="<option value="+str(result[0])+">"+str(result[0])+"</option>"
    return rtnames  

@app.route('/getcourseids', methods =['GET', 'POST'])

def getcourseids():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM course")
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+="<option value="+str(result[0])+">"+str(result[0])+"</option>"
    return rtnames  

@app.route('/getinstructorids', methods =['GET', 'POST'])

def getsinstructorids():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM instructor")
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+="<option value="+str(result[0])+">"+str(result[0])+"</option>"
    return rtnames 

@app.route('/getexperimentids', methods =['GET', 'POST'])

def getexperimentids():
    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM experiments")
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+="<option value="+str(result[0])+">"+str(result[0])+"</option>"
    return rtnames 

@app.route('/getsessiondetails', methods =['GET', 'POST'])

def getsessiondetails():
    lsid=request.form.get('lsid')
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM lab_session where lsid=%s",(lsid,))
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+=str(result)+","
    return rtnames   

@app.route('/getcoursedetails', methods =['GET', 'POST'])

def getcoursedetails():
    course_code=request.form.get('course_code')
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM course where course_code=%s",(course_code,))
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+=str(result)+","
    return rtnames   
@app.route('/getexperimentdetails', methods =['GET', 'POST'])

def getexperimentdetails():
    experiment_number=request.form.get('experiment_number')
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM experiments where experiment_number=%s",(experiment_number,))
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+=str(result)+","
    return rtnames   

@app.route('/getinstructordetails', methods =['GET', 'POST'])

def getsinstructordetails():
    instructor_id=request.form.get('instructor_id')
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM instructor where instructor_id=%s",(instructor_id,))
    DBData = cursor.fetchall() 
    cursor.close()
    
    rtnames=''
    for result in DBData:
        print(result)
        rtnames+=str(result)+","
    return rtnames




@app.route('/adminav', methods =['GET', 'POST'])
def adminav():
    return render_template('adminnav.html')


if __name__ == '__main__':
    app.run(debug=True)