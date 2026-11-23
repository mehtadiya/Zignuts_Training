function sumOfNumber(str){
    let sum=0;

    for(let i=0;i<str.length;i++){
        if(!isNaN(str[i]) && str[i]!==" "){
            sum+= Number(str[i]);
        }
    }

    return sum;
}

console.log(sumOfNumber("foo8bar8cat2tc2"));