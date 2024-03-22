import requests
from flask import Flask, redirect, url_for, render_template, request
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
submitted_times = []
text  = []
idex =[]
app = Flask(__name__)
@app.route("/",methods = ["POST","GET"])
def home():
    if request.method == "POST":
        tmptime = request.form["date"]
        texttmp = request.form["text"]
        if(texttmp.strip() and tmptime.strip() ):
            text.append(texttmp)
            idex.append(str(len(idex)+1))
            submitted_times.append(tmptime)
            showlist()
            return redirect(url_for("home"))
    return render_template("index.html",returndata = zip(idex,text,submitted_times)) 
@app.route('/delete_item/<string:t>', methods=['POST'])
def delete_item(t):
    for i in  range(len(idex)):
        if(len(idex)>i and idex[i]==t):
            submitted_times.pop(i)
            text.pop(i)
            idex.pop(i)
            break
    showlist()
    rebulitid()
    return redirect(url_for("home"))
def send_line_message(text):
    url = 'https://notify-api.line.me/api/notify'
    token = 'k7dYHzlRgyua5N2Jwn272Givwp4Jma4xIThSG7v7NxF'#<-測時群k開頭#'Xp7ruD96WOMmYR4btIaclRxSlesHIraVsfWLH361SRC'
    headers = {'Authorization': 'Bearer ' + token}
    data = {'message': text}  # 修改成您想发送的消息

    # 发送 POST 请求
    response = requests.post(url, headers=headers, data=data)

    # 打印响应信息
    print(response.text)

def check_and_send():
    # 获取今天的日期和当前时间
    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H")
    # 遍历 time 列表
    for i in range(len(submitted_times)):
        tmptime = submitted_times[i]
            # 如果日期是今天且当前时间是晚上7:30，发送 Line 消息并更新状态
        if tmptime == today and current_time == "00":
            send_line_message(text[i])
            text.pop(i)
            idex.pop(i)
            submitted_times.pop(i)
    showlist()
    rebulitid()
def showlist():
    print(submitted_times)
    print(text)
    print(idex)  
def rebulitid():
    for i in range(len(idex)):
        idex[i] = str(i+1)
if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(check_and_send, 'interval', minutes=1)  # 每分钟执行一次
    scheduler.start()

    app.run(host='0.0.0.0')
