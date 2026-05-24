from flask import Flask, render_template, request
import line_file
import check_file

app = Flask(__name__) 

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/จอง')
def จองโต๊ะ():
    return render_template('จอง.html')

@app.route('/โต๊ะว่าง', methods=['POST'])
def โต๊ะว่าง():
    รอบเวลา = request.form['รอบเวลา']
    โต๊ะ = line_file.get_free_tables(รอบเวลา)
    return render_template('จอง.html', โต๊ะ=โต๊ะ, รอบเวลา=รอบเวลา)

@app.route('/ยืนยันจอง', methods=['POST'])
def ยืนยันจอง():
    รอบเวลา = request.form['รอบเวลา']
    หมายเลขโต๊ะ = request.form['หมายเลขโต๊ะ']
    ชื่อ = request.form['ชื่อ']
    line_file.book_table(รอบเวลา, หมายเลขโต๊ะ, ชื่อ)
    return render_template('สำเร็จ.html', ชื่อ=ชื่อ, หมายเลขโต๊ะ=หมายเลขโต๊ะ)

@app.route('/เช็คโต๊ะ', methods=['GET', 'POST'])
def เช็คโต๊ะ():
    โต๊ะจอง = []
    รอบเวลา = None
    if request.method == 'POST':
        รอบเวลา = request.form['รอบเวลา']
        โต๊ะจอง = check_file.get_booked_tables(รอบเวลา)
    return render_template('เช็คโต๊ะ.html', โต๊ะจอง=โต๊ะจอง, รอบเวลา=รอบเวลา)

app.run(debug=True)