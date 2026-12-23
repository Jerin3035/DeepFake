const input=document.getElementById("image");

if(input){

input.addEventListener("change",()=>{

const file=input.files[0];

if(file){

document.querySelector("label").innerHTML=
"✅ "+file.name;

}

});

}