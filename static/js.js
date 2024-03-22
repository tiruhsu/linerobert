var data = document.getElementsByName("date")[0];
var textarea = document.getElementsByName("text")[0];
var submit = document.getElementById("submit");
console.log(textarea);
console.log(submit);
console.log(data);
submit.addEventListener("click",function(){
    console.log(data);
    if(!data.value.trim.lenght==0 || !data.value ){
        alert("請輸入日期");
    }
    if(!textarea.value.trim.lenght==0 || !textarea.value ){
        alert("請輸入提醒內容");
    }
})