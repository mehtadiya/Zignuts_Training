// Write a program to check whether two strings are anagrams. Example: "listen" and "silent" → Anagram.


function anagram(str1, str2){
    let arr1= str1.split("");
    let arr2= str2.split("");
    arr1.sort();
    arr2.sort();
    if(arr1.join("") === arr2.join("")){
        return "Anagram";
    }else{
        return "Not";
    }
}


console.log(anagram("listen", "silent"));
console.log(anagram("liten", "silent"));