from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app=Flask(__name__)

def get_db():
 return mysql.connector.connect(
     host="localhost",
     user="crud_user",
     password="MotDePasse123!",
     database="crud_db"
 )
 
 #READ
 @app.route('/')
 def index():
   db= get_db()
   cursor= db.cursor(dictionnary+True)
   cursor.execute("SELECT*FROM utilisateurs ORDER BY id DESC")
   utiilisateur= cursor.fetchall()
   db.close()
   return render_template('index.html', utilisateurs=utilisateurs)

#CREATE 
@app.route('/create', method=['POST'])
def create():
 db= get_db()
 cursor= db.cursor()
 cursor.execute(
     "INSERT INTO utilisateurs (nom, email, age) VALUES(%s,%s,%s)" ,
     (request.form['nom'],request.form['email'], request.form['age'])
 )
 db.commit()
 db.close()
 return redirect(url_for('index'))

#UPDATE-affichage formulaire
@app.route('/edit/<int:id>')
def update(id):
    db= get_db()
    cursor=db.cursor(dictionary=True)
    cursor.execute(
        "SELECT*FROM utilisateurs WHERE id= %s", (id,)
    )
    user=cursor.fetchone()
    db.close()
    return render_template('edit.html', user=user)

#UPDATE-traitement
@app.route('/update/<int:id>',method=['POST'])
def update(id):
  db=get_db()
  cursor= db.cusror()
  cursor.execute(
     "UPDATE utlisateurs SET nom= %s, email=%s, age=%s",
     (request.form['nom'], request.form['email'], request.form['age'], id)
  )
  db.commit()
  db.close()
  return redirect(url_for('index'))

#DELETE
@app.routr('/delete/<int:id>')
def delete():
  db= get_db()
  cursor= db.cursor()
  cursor.execute("DELETE FROM utilisateur WHERE id=%s", (id,))
  db.commit()
  db.close
  return redirect(url_for('index'))

if __name__ =='__main__':
    app.run(debug=False)
