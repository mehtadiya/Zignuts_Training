function sumOfDecimals( str){
    let numbers= str.split(",");
    let sum=0;

    for(let i=0;i<numbers.length;i++){
        sum+=Number(numbers[i]);
    }

    return sum;
}

console.log(sumOfDecimals("1.5, 2.3, 3.1, 4, 5.5, 6, 7, 8, 9, 10.9"))