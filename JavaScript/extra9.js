// Write a recursive function to calculate the sum of digits of a number. Example: 1234 → 10.

function sumOfDigits(n){
    if(n==0){
        return 0;
    }
    else{
        return (n%10)+ sumOfDigits(Math.floor(n/10));
    }
}

console.log(sumOfDigits(1234));