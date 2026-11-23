// Write a program to find the missing number in an array. Example: [1,2,3,5,6] → 4.

function findMissingNumber(arr){
    let length=arr.length;
    for(let i=1;i<=length+1;i++){
        if(!arr.includes(i)){
            return i;
        }
    }
}

console.log(findMissingNumber([1,2,3,5,6,4]));