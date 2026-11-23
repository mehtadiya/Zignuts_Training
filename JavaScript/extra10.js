// Write a JavaScript function that finds which element appears the maximum number of times in an array.


function frequentElement(arr){
    let frequency={};

    for(let i=0;i<arr.length;i++){
        let num=arr[i];

        if(num in frequency){
            frequency[num]++;
        }else{
            frequency[num]=1;
        }

    
    }

    let max=0;
    let maxElement;
    for(let key in frequency){
        if(frequency[key]> max){
            max=frequency[key];
            maxElement= key;
        }
    }

    return maxElement;
}

console.log(frequentElement([1, 2, 3, 2, 4, 2, 3, 3, 3,4,4,4,4]));