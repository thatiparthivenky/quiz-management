#project on quiz system
#connection blw python and database

#    DATABASE Connection

import mysql.connector as db
import datetime
con = db.connect(user = 'root', password = 'mysql', host = 'localhost', database = 'venkatesh')
cur = con.cursor()

# Admin login
def admin_login():
    username = input('enter admin username :')
    password = input('enter admin password :')

    if username == 'admin' and password =='vcube123':
        print('admin logging successfully')
        return True
    else:
        print('Invalid  Admin name or password')
        return False
#user login
def user_pre(username):
    query='select count(*) from users where user_name=%s'
    value=[username]
    cur.execute(query,value)
    count=cur.fetchone()[0]
    return count
def user_login1(username):
    if user_pre(username):
        password = input('enter password :')
        query='select mobile_no from users where user_name=%s'
        value=[username]
        cur.execute(query,value)
        a=cur.fetchone()[0]
        if a==password:
            return True
        else:
            print('wrong password')
    else:
       print('there is no user with that id')
        
# Add questions

def add_question():
    question_type = input('enter technology (python/sql): ')
    if question_type == 'python' or question_type == 'sql':
        question = input('enter question: ')
        a = input('option A: ')
        b = input('option B: ')
        c = input('option C: ')
        d = input('option D: ')
        correct = input('enter correct option(A/B/C/D): ')

        insert_sql = '''insert into questions(question_type,question,option_a,
                        option_b,option_c,option_d,correct_option)
                        values(%s,%s,%s,%s,%s,%s,%s)'''
        
        values = [question_type,question,a,b,c,d,correct]
        cur.execute(insert_sql,values)
        con.commit()
        print('add question successfully')
    else:
        print('choose correct technology')

def modify_question():
    qid = int(input('enter q_id to modify: '))
    new_question = input('enter new question')
    a = input('option A: ')
    b = input('option B: ')
    c = input('option C: ')
    d = input('option D: ')
    correct = input('enter correct option(A/B/C/D): ')

    update_sql = '''update questions set question = %s,option_a = %s,
                    option_b = %s,option_c = %s,option_d = %s,correct_option = %s where q_id = %s'''
          
    
    values = [new_question,a,b,c,d,correct,qid]
   
    cur.execute(update_sql,values)
    con.commit()
    print('question updated successfully')
    


def delete_question():
    qid = int(input('enter q_id to delete: '))
    delete_sql = 'delete from questions where q_id = %s'
    cur.execute(delete_sql,(qid,))
    con.commit()
    print('question is deleted')
   

def view_allquestions():
    cur.execute('select * from questions')
    rows = cur.fetchall()
    for row in rows:
        print('view all the questions',row)

    
def view_allusers():
    cur.execute('select*from users')
    rows = cur.fetchall()
    for row in rows:
        print('show user details',row)

# show top 3 highest scores
def show_highest_scores():
    print("\n Top 3 Highest Scores:")
    cur.execute('SELECT user_name, score, quiz_time FROM users ORDER BY score DESC, quiz_time ASC LIMIT 3')
    top_scores = cur.fetchall()
    if top_scores:
        for idx, row in enumerate(top_scores, start=1):
            name, score, time = row
            print(f"{idx}. {name} - Score: {score} - Time: {time}")
    else:
        print("No scores yet!")    
    

#users table

#users table
def user_login():
    name = input('enter your name: ')
    mobile = input('enter your mobile number: ')
    query='insert into users (user_name,mobile_no) values (%s,%s)'
    values=[name,mobile]
    cur.execute(query,values)
    con.commit()
    print('user login successfully')

def take_quiz(username):
    # select technology
    tech = input('select technology (python/sql): ')
    cur.execute('select * from questions where question_type = %s',(tech,))
    questions = cur.fetchall()

    if not questions:
        print('no questions for this technology')
        
    else:
        print(f'starting {tech} Quiz')
        score = 0

        for q in questions:
            print(f'Q{q[0]}. {q[2]}')
            print(f'A){q[3]}')
            print(f'B){q[4]}')
            print(f'C){q[5]}')
            print(f'D){q[6]}')

            answer = input('your answer (A/B/C/D): ').strip().upper()

            if answer == q[7].upper():
                print('correct answer')
                score = score+1

            else:
                print(f'Wrong!.. correct answer is: {q[7]}')
                
        print(f'Your final score: {score}/{len(questions)}')

        insert_sql = 'update users set score = %s,quiz_time = %s where user_name = %s'
        values = [score,datetime.datetime.now(),username]
        cur.execute(insert_sql,values)
        con.commit()
        print('Your result is saved')

        show_highest_scores()
        


def admin():
    if admin_login():
        while True:
            print('----Admin menu----')
            print('1) Add questions')
            print('2) Modify questions')
            print('3) Delete questions')
            print('4) view all questions')
            print('5) view all users')
            print('6) Back to main menu')

            choice = input('enter your choice: ')

            if choice == '1':
                
                add_question()
            elif choice == '2':
                modify_question()
            elif choice == '3':
                delete_question()
            elif choice == '4':
                view_allquestions()
            elif choice == '5':
                view_allusers()
            elif choice == '6':
                break
            else:
                print('invalid choice')
                
            
def user():
    while True:
        print('----user menu----')
        print('1.user signin')
        print('2.take test')
        print('3.Back to main menu')

        choise = input('enter your choice')

        if choise=='1':
            user_login()
        elif choise=='2':
            a=input('enter username')
            if user_login1(a):
                take_quiz(a)
        elif choise=='3':
            break
        else:
            print('invalid choise')

            
while True:
    print('----Quiz system----')
    print('1. Admin')
    print('2.User take quiz')
    print('3.Exit')

    choice = input('enter your choice: ')

    if choice == '1':
        admin()
    elif choice == '2':
        user()
        
    elif choice == '3':
        print('Thank you! Good bye!')
        break
    else:
        print('Invalid choice')
            
cur.close()
con.close()




    
