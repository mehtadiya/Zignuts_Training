// Write a program to count the frequency of each character in a string. Example: "hello" → h:1, e:1, l:2, o:1.

function countFrequency(str){
    let dict= {} 
        for(let s of str){
            if(s in dict){
                dict[s]++;
            }else{
                dict[s]=1;
            }
            
        }
        return dict;
}

console.log(countFrequency("hellloooo"));