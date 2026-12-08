function validar(){
    var edad = Number(document.getElementById('edad').value);
    if (edad== "" || edad==0){
        alert("Valor invalido")
    }
    else{
        if (edad >= 18) {
          alert("Eres mayor de edad");
        } else {
          alert("Eres menor de edad");
        }
    }
}