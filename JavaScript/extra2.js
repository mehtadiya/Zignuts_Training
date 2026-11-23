// Write a program to find the second largest number in an array. Example: [10, 5, 30, 20] → 20.

function secondLargest(arr){
    let set= new Set(arr);
    let newarr= [...set];
    newarr.sort((a,b)=>b-a);//Descending order
    return newarr[1];
}

console.log(secondLargest([10,15,1,5,7,19]));