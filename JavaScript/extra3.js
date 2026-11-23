// Write a program to remove duplicate elements from an array. Example: [1,2,2,3,3,4] → [1,2,3,4].

function removeDuplicate(arr){
    let set=new Set(arr);
    let newarr=[...set];
    return newarr;
}

console.log(removeDuplicate([2,2,3,3,4,1,2,1]));